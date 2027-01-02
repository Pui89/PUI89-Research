#!/usr/bin/env python3
"""Build readable DOCX/PDF and a validated ZIP from the canonical 12 Markdown manuscripts."""
from __future__ import annotations
import hashlib, json, shutil, zipfile, re
from pathlib import Path
from datetime import datetime, timezone
import markdown
from bs4 import BeautifulSoup, NavigableString, Tag
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted, Image as RLImage
import cairosvg
from pypdf import PdfReader
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "papers" / "q1_12_topic_parallel"
OUT = ROOT / "dist" / "PUI89_12_Paper_Release"
IDS = ["C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"]
REGISTRY = ROOT / "docs" / "q1-publication" / "PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md"
ADDENDA = ROOT / "tools" / "q1_manuscript_addenda_20270102.json"

def xml_safe(text):
    # WordprocessingML is XML 1.0; remove forbidden control/surrogate code points.
    return "".join(ch for ch in text if ch in "\t\n\r" or (ord(ch) >= 0x20 and not (0xD800 <= ord(ch) <= 0xDFFF) and ord(ch) not in (0xFFFE,0xFFFF)))

def html_blocks(text):
    text = xml_safe(text)
    soup = BeautifulSoup(markdown.markdown(text, extensions=["tables","fenced_code","sane_lists"]), "html.parser")
    return [x for x in soup.contents if isinstance(x, Tag)]

def resolve_figure(src, topic):
    rel = Path(src)
    candidates = [PAPER_DIR / rel, PAPER_DIR / "supplementary" / rel] if not rel.is_absolute() else [rel]
    candidates.append(ROOT / rel)
    source = next((p for p in candidates if p.exists()), None)
    if source is None: raise SystemExit(f"Referenced figure missing for {topic}: {src}")
    if source.suffix.lower() == ".svg":
        rendered = OUT / "_rendered_figures" / f"{topic}_{source.stem}.png"
        rendered.parent.mkdir(parents=True, exist_ok=True)
        cairosvg.svg2png(url=str(source), write_to=str(rendered), output_width=1800)
        return source, rendered
    return source, source

def copy_source_tree(source_dir, destination_dir, suffixes):
    if not source_dir.exists(): return 0
    copied=0
    for source in source_dir.rglob("*"):
        if source.is_file() and source.suffix.lower() in suffixes:
            target=destination_dir/source.relative_to(ROOT)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source,target); copied+=1
    return copied

def words(text): return len(text.split())
def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""): h.update(chunk)
    return h.hexdigest()

def build_docx(text, path, topic):
    doc=Document()
    sec=doc.sections[0]
    sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72)
    sec.left_margin=Inches(.82); sec.right_margin=Inches(.82)
    doc.styles["Normal"].font.name="Times New Roman"; doc.styles["Normal"].font.size=Pt(10.5)
    for s in ("Heading 1","Heading 2","Heading 3"): doc.styles[s].font.name="Times New Roman"
    doc.styles["Heading 1"].font.color.rgb=RGBColor(31,78,121)
    for block in html_blocks(text):
        imgs=block.find_all("img")
        if imgs:
            for img in imgs:
                _,png=resolve_figure(img.get("src",""),topic)
                p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                p.add_run().add_picture(str(png),width=Inches(6.0))
                cap=doc.add_paragraph(img.get("alt",""),style="Caption")
                cap.alignment=WD_ALIGN_PARAGRAPH.CENTER
            continue
        n=block.name
        if n in ("h1","h2","h3","h4"):
            level=min(int(n[1]),3)
            p=doc.add_heading(block.get_text(" ",strip=True),level=level)
            if level==1: p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        elif n=="p":
            p=doc.add_paragraph()
            for node in block.children:
                if isinstance(node,NavigableString): p.add_run(str(node))
                elif isinstance(node,Tag):
                    run=p.add_run(node.get_text())
                    run.bold=node.name in ("strong","b"); run.italic=node.name in ("em","i")
                    if node.name=="code": run.font.name="Consolas"
        elif n in ("ul","ol"):
            style="List Bullet" if n=="ul" else "List Number"
            for li in block.find_all("li",recursive=False): doc.add_paragraph(li.get_text(" ",strip=True),style=style)
        elif n=="table":
            rows=block.find_all("tr")
            if rows:
                cols=max(len(r.find_all(["th","td"],recursive=False)) for r in rows)
                tbl=doc.add_table(rows=0,cols=cols); tbl.style="Light Shading Accent 1"; tbl.alignment=WD_TABLE_ALIGNMENT.CENTER
                for ri,tr in enumerate(rows):
                    cells=tr.find_all(["th","td"],recursive=False); row=tbl.add_row()
                    for ci,cell in enumerate(cells):
                        row.cells[ci].text=cell.get_text(" ",strip=True)
                        row.cells[ci].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                        if ri==0:
                            for run in row.cells[ci].paragraphs[0].runs: run.bold=True
                doc.add_paragraph()
        elif n=="pre":
            p=doc.add_paragraph(); r=p.add_run(block.get_text()); r.font.name="Consolas"; r.font.size=Pt(8)
        elif n=="blockquote": doc.add_paragraph(block.get_text(" ",strip=True),style="Quote")
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run(f"PUI89 Research | {topic} | Development manuscript; see evidence register").font.size=Pt(8)
    doc.core_properties.title=f"PUI89 {topic} Research Manuscript"
    doc.core_properties.subject="Development manuscript; not certified submission-ready"
    doc.save(path)

def build_pdf(text,path,topic):
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name="PaperTitleX",parent=styles["Title"],fontName="Times-Bold",fontSize=16,leading=20,alignment=1,spaceAfter=14))
    styles.add(ParagraphStyle(name="Head2X",parent=styles["Heading2"],fontName="Times-Bold",fontSize=12,leading=14,textColor=colors.HexColor("#1F4E79"),spaceBefore=7,spaceAfter=3))
    styles.add(ParagraphStyle(name="Head3X",parent=styles["Heading3"],fontName="Times-Bold",fontSize=10,leading=12,spaceBefore=6,spaceAfter=3))
    styles.add(ParagraphStyle(name="BodyX",parent=styles["BodyText"],fontName="Times-Roman",fontSize=8.5,leading=10.5,spaceAfter=4))
    styles.add(ParagraphStyle(name="SmallX",parent=styles["BodyText"],fontName="Courier",fontSize=7,leading=9))
    story=[]
    for block in html_blocks(text):
        imgs=block.find_all("img")
        if imgs:
            for img in imgs:
                _,png=resolve_figure(img.get("src",""),topic)
                story.append(RLImage(str(png),width=92*mm,height=58*mm,kind="proportional"))
                if img.get("alt"): story.append(Paragraph(escape(img.get("alt")),styles["SmallX"]))
            continue
        n=block.name; txt=block.get_text(" ",strip=True)
        if n=="h1": story.append(Paragraph(escape(txt),styles["PaperTitleX"]))
        elif n=="h2": story.append(Paragraph(escape(txt),styles["Head2X"]))
        elif n in ("h3","h4"): story.append(Paragraph(escape(txt),styles["Head3X"]))
        elif n=="p": story.append(Paragraph(escape(txt),styles["BodyX"]))
        elif n in ("ul","ol"):
            for i,li in enumerate(block.find_all("li",recursive=False),1):
                marker="•" if n=="ul" else f"{i}."
                story.append(Paragraph(escape(marker+" "+li.get_text(" ",strip=True)),styles["BodyX"]))
        elif n=="table":
            data=[]
            for tr in block.find_all("tr"):
                cells=[Paragraph(escape(td.get_text(" ",strip=True)),styles["SmallX"]) for td in tr.find_all(["th","td"],recursive=False)]
                if cells: data.append(cells)
            if data:
                cols=max(map(len,data))
                for row in data: row.extend([""]*(cols-len(row)))
                t=Table(data,repeatRows=1,hAlign="LEFT")
                t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),.35,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#D9EAF7")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
                story.extend([Spacer(1,4),t,Spacer(1,8)])
        elif n=="pre": story.append(Preformatted(block.get_text(),styles["SmallX"]))
        elif n=="blockquote": story.append(Paragraph(escape(txt),styles["BodyX"]))
    def footer(canvas,doc):
        canvas.saveState(); canvas.setFont("Times-Roman",7); canvas.setFillColor(colors.grey)
        canvas.drawCentredString(A4[0]/2,10*mm,f"PUI89 | {topic} | Development manuscript | Page {doc.page}")
        canvas.restoreState()
    SimpleDocTemplate(str(path),pagesize=A4,rightMargin=14*mm,leftMargin=14*mm,topMargin=13*mm,bottomMargin=14*mm,title=f"PUI89 {topic}").build(story,onFirstPage=footer,onLaterPages=footer)

def main():
    if not REGISTRY.exists(): raise SystemExit("Canonical registry missing; refusing build")
    if not ADDENDA.exists(): raise SystemExit("Topic-specific addenda missing; refusing build")
    addenda=json.loads(ADDENDA.read_text(encoding="utf-8"))
    if set(addenda) != set(IDS): raise SystemExit("Addenda IDs do not match canonical 12 IDs")
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    report_dir=PAPER_DIR/"reviewer_reports"
    source_root=OUT/"source_code"
    source_counts={
        "pui89_core":copy_source_tree(ROOT/"src"/"pui89_core",source_root,{".py"}),
        "research_tools":copy_source_tree(ROOT/"research_tools",source_root,{".py"}),
        "q1_configs":copy_source_tree(ROOT/"config"/"q1_experiments",source_root,{".yaml",".yml"}),
    }
    test_root=source_root/"tests"
    test_root.mkdir(parents=True,exist_ok=True)
    test_names=["test_c01_appearance.py","test_h02_evidence_outcomes.py","test_s02_vibration.py","test_topic_generators.py","test_synthetic_semantics.py","test_group_split.py","test_statistical_evaluation.py","test_multimodal_synthetic.py","test_temporal_sequences.py","test_physics_simulator.py","test_q1_multiseed_synthetic.py"]
    source_counts["tests"]=0
    for name in test_names:
        candidate=ROOT/"tests"/name
        if candidate.exists(): shutil.copy2(candidate,test_root/name); source_counts["tests"]+=1
    evidence_bundle=OUT/"source_evidence"
    source_counts["evidence"]=copy_source_tree(PAPER_DIR/"evidence",evidence_bundle,{".md",".json",".csv",".yaml",".yml"})
    protocol_dir=OUT/"source_evidence"/"docs"/"q1-publication"
    protocol_names=["PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md","PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md","PUI89_12_TOPIC_LITERATURE_DOI_EVIDENCE_LEDGER_20270101.md","PUI89_LITERATURE_DISCOVERY_SEARCH_LOG_20270102.md"]
    source_counts["protocol_docs"]=0
    for name in protocol_names:
        candidate=ROOT/"docs"/"q1-publication"/name
        if candidate.exists():
            target=protocol_dir/name; target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(candidate,target); source_counts["protocol_docs"]+=1
    tool_bundle=source_root/"tools"; tool_bundle.mkdir(parents=True,exist_ok=True)
    shutil.copy2(Path(__file__),tool_bundle/Path(__file__).name)
    shutil.copy2(ADDENDA,tool_bundle/ADDENDA.name)
    rows=[]
    expected_figures={}
    for topic in IDS:
        src=PAPER_DIR/f"{topic}.md"
        if not src.exists(): raise SystemExit(f"Missing canonical manuscript {topic}")
        source_text=src.read_text(encoding="utf-8")
        if not source_text.lstrip().startswith("#"): raise SystemExit(f"Missing title {topic}")
        text=xml_safe(source_text.rstrip()+"\n")
        blocks=html_blocks(text)
        if len(blocks)<20: raise SystemExit(f"Markdown structure collapsed for {topic}: only {len(blocks)} blocks")
        count=words(text)
        if count<1000: raise SystemExit(f"Unexpectedly short manuscript {topic}: {count}")
        (OUT/f"{topic}.md").write_text(text,encoding="utf-8")
        build_docx(text,OUT/f"{topic}.docx",topic)
        build_pdf(text,OUT/f"{topic}.pdf",topic)
        supp=OUT/"supplementary"/topic; supp.mkdir(parents=True)
        figure_dir=supp/"figures"; figure_dir.mkdir(parents=True)
        figure_sources=[]
        parsed_blocks=html_blocks(text)
        supplementary_source=PAPER_DIR/"supplementary"/f"{topic}_SUPPLEMENTARY.md"
        supplementary_text=supplementary_source.read_text(encoding="utf-8") if supplementary_source.exists() else ""
        for parsed in parsed_blocks + html_blocks(supplementary_text):
            for image_node in parsed.find_all("img"):
                source,_=resolve_figure(image_node.get("src",""),topic)
                if source not in figure_sources: figure_sources.append(source)
        for source in figure_sources: shutil.copy2(source,figure_dir/source.name)
        expected_figures[topic]=sum(len(parsed.find_all("img")) for parsed in parsed_blocks)
        if supplementary_source.exists():
            shutil.copy2(supplementary_source,supp/f"{topic}_SUPPLEMENTARY.md")
        cfg=ROOT/"config"/"q1_experiments"/f"{topic}.yaml"
        if cfg.exists():
            cfg_dir=supp/"config"; cfg_dir.mkdir(parents=True,exist_ok=True); shutil.copy2(cfg,cfg_dir/cfg.name)
        topic_evidence=[p for p in (PAPER_DIR/"evidence").glob(f"{topic}*") if p.is_file()]
        if topic_evidence:
            ev_dir=supp/"evidence"; ev_dir.mkdir(parents=True,exist_ok=True)
            for p in topic_evidence: shutil.copy2(p,ev_dir/p.name)
        review=report_dir/f"{topic}_REVIEW.md"
        if review.exists(): shutil.copy2(review,supp/review.name)
        (supp/"README.md").write_text(
            f"# {topic} supplementary material\n\n"
            "This folder includes the internal reviewer report available at build time. "
            "Underlying source, configurations, evidence and dataset assets remain at their canonical repository paths; "
            "this package does not claim to duplicate or independently validate them.\n\n"
            f"Canonical manuscript path: papers/q1_12_topic_parallel/{topic}.md\n"
            "See the master evidence register for evidence states and limitations.\n",encoding="utf-8")
        (supp/f"{topic}_EXTENDED_APPENDIX.md").write_text(addenda[topic].strip()+"\n",encoding="utf-8")
        pdf_pages=len(PdfReader(str(OUT/f"{topic}.pdf")).pages)
        rows.append({"id":topic,"source_word_count":words(source_text),"main_paper_word_count":count,"supplementary_appendix_word_count":words(addenda[topic]),"docx":"GENERATED","pdf":"GENERATED","pdf_pages":pdf_pages,"page_limit_max":8,"page_limit_status":"PASS" if pdf_pages<=8 else "HOLD","reviewer_report":"PRESENT" if review.exists() else "MISSING","appendix":"SEPARATE_SUPPLEMENT","main_figures_embedded":expected_figures[topic],"supplementary_figures_included":max(0,len(figure_sources)-expected_figures[topic])})
    reg=PAPER_DIR/"PUI89_12_PAPER_REVIEW_AND_EVIDENCE_REGISTER_20270102.md"
    if reg.exists(): shutil.copy2(reg,OUT/reg.name)
    (OUT/"BUILD_REPORT.json").write_text(json.dumps({
        "built_at_utc":datetime.now(timezone.utc).isoformat(),
        "canonical_registry":str(REGISTRY.relative_to(ROOT)),
        "topics":rows,
        "page_limit_audit":{"maximum_pages":8,"papers_within_limit":sum(1 for r in rows if r["pdf_pages"]<=8),"papers_over_limit":sum(1 for r in rows if r["pdf_pages"]>8),"all_within_limit":all(r["pdf_pages"]<=8 for r in rows),"note":"Internal generic A4 PDF page count; not journal-template compliance."},
        "limitations":["Main Papers retain the primary research question, methods, key results and limitations; extended derivations and detailed evidence are separated into topic supplements. Internal page-limit compliance does not establish journal-specific formatting or scientific readiness.","Supplementary folders contain internal reviewer reports and technical appendices; they do not fabricate datasets or unverified physical results.","N02 remains proposed/documented only.","Literature verification is preliminary and references remain subject to full-text/source-level audit."],
        "canonical_ids":IDS,
        "source_bundle_counts":source_counts
    },indent=2),encoding="utf-8")
    (OUT/"SOURCE_AND_EVIDENCE_INDEX.md").write_text(
        "# Source and evidence index\n\n"+
        "Canonical registry: docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md\n\n"+
        "Manuscript source: papers/q1_12_topic_parallel/{ID}.md\n"+
        "Topic-specific appendices: tools/q1_manuscript_addenda_20270102.json\n"+
        "Reviewer reports: papers/q1_12_topic_parallel/reviewer_reports/{ID}_REVIEW.md\n"+
        "Evidence and generator sources remain at their original repository paths; this release does not claim to duplicate unavailable binary datasets.\n",
        encoding="utf-8")
    for topic in IDS:
        doc_check=Document(OUT/f"{topic}.docx")
        expected_images=expected_figures[topic]
        if len(doc_check.paragraphs)<20: raise SystemExit(f"DOCX structure collapsed: {topic}")
        if len(doc_check.inline_shapes)<expected_figures.get(topic,0): raise SystemExit(f"DOCX missing embedded figures for {topic}: {len(doc_check.inline_shapes)} < {expected_figures.get(topic,0)}")
        if (OUT/f"{topic}.pdf").stat().st_size<1000: raise SystemExit(f"PDF too small: {topic}")
        pdf_check=PdfReader(str(OUT/f"{topic}.pdf"))
        if len(pdf_check.pages)<2: raise SystemExit(f"Unreadable/empty PDF: {topic}")
        extracted=" ".join(page.extract_text() or "" for page in pdf_check.pages)
        if len(extracted)<1000: raise SystemExit(f"PDF text extraction too short: {topic}")
    manifest=[]
    for p in sorted(OUT.rglob("*")):
        if p.is_file(): manifest.append(f"{digest(p)}  {p.relative_to(OUT).as_posix()}")
    (OUT/"SHA256SUMS.txt").write_text("\n".join(manifest)+"\n",encoding="utf-8")
    zip_path=ROOT/"dist"/"PUI89_12_Paper_Release.zip"
    with zipfile.ZipFile(zip_path,"w",zipfile.ZIP_DEFLATED) as z:
        for p in sorted(OUT.rglob("*")):
            if p.is_file(): z.write(p,p.relative_to(OUT.parent))
    with zipfile.ZipFile(zip_path) as z:
        bad=z.testzip()
        if bad: raise SystemExit(f"ZIP integrity failure: {bad}")
    print(json.dumps({"status":"PASS" if all(r["pdf_pages"]<=8 for r in rows) else "BUILD_COMPLETE_PAGE_LIMIT_HOLD","topics":rows,"page_limit_audit":{"maximum_pages":8,"papers_within_limit":sum(1 for r in rows if r["pdf_pages"]<=8),"papers_over_limit":sum(1 for r in rows if r["pdf_pages"]>8)},"zip":str(zip_path.relative_to(ROOT)),"zip_bytes":zip_path.stat().st_size,"zip_sha256":digest(zip_path)},indent=2))

if __name__=="__main__": main()
