# PUI89 Six-Product Prototype BOM Worksheets

**Version:** 0.1 · **Updated:** 29 November 2026  
**Status:** Structured scoping worksheets. No part is selected, quoted, purchased, or validated.

These CSV files turn the existing [Prototype BOM & Cost Framework](../PROTOTYPE_BOM_AND_COST_FRAMEWORK.md) into six item-level worklists. Every unknown value is deliberately marked `TBD`; no supplier, manufacturer, country of origin, part number, quantity, or price is invented.

## Worksheets

| Product | Worksheet | First-prototype boundary |
|---|---|---|
| Coconut Harvest AI | [CSV](01-coconut-harvest-ai.csv) | Controlled RGB-vision bench demonstrator, not a harvesting robot |
| PUI89 Sentinel | [CSV](02-pui89-sentinel.csv) | Supervised quadruped inspection demonstrator; no X-ray/narcotics scope |
| AI HOME | [CSV](03-ai-home.csv) | Indoor four-wheel assistance demonstrator |
| AI NOMAD | [CSV](04-ai-nomad.csv) | Discreet suitcase-style four-wheel mobile assistant |
| AI Global SUV | [CSV](05-ai-global-suv.csv) | Removable advisory-only research kit; donor vehicle excluded |
| AI Step-Through Scooter | [CSV](06-step-through-scooter.csv) | Removable advisory-only research kit; donor scooter excluded |

## Column policy

- `manufacturer`, `exact_part_number`, `country_of_origin`, `origin_evidence_url`, `supplier`, and `supplier_url` require direct evidence.
- `unit_price` must be accompanied by currency, price type, source and date. Distinguish supplier quotation, public list price, historical price and engineering allowance.
- `quantity` stays TBD until the architecture and prototype configuration are frozen.
- `compatibility_review` remains NOT_ASSESSED until electrical, mechanical, software, thermal, safety and lifecycle compatibility are checked.
- For non-Chinese-origin requirements, verify country of manufacture for the exact part. Brand headquarters or reseller location is not origin evidence.
- Do not double-count chips embedded in purchased boards/modules. Record embedded CPU/GPU/NPU/MCU/memory/CMOS/IMU/GNSS/motor-driver/power IC details as specifications unless purchased separately.

## Cost roll-up

For each product and frozen revision:

1. Hardware subtotal = sum of verified unit price × quantity.
2. Add fabrication, assembly, integration, calibration, test fixtures and consumables as separately evidenced lines.
3. Add shipping, duties and taxes separately.
4. Add contingency only as an explicit planning allowance with rationale.
5. Publish a total only when the configuration, quantity, price evidence and exclusions are auditable.

**Current verified prototype cost for all six products: TBD.** The worksheets do not imply that an estimate is complete. Sentinel's previously discussed preliminary planning allowance must remain separate from verified supplier-backed cost until independently refreshed and supported.

## Next evidence gates

1. Freeze a minimum demonstrator configuration for each product.
2. Define target specifications and acceptable substitutes per component.
3. Research exact parts from permitted non-Chinese-origin manufacturers/suppliers.
4. Capture dated prices and country-of-origin evidence.
5. Check compatibility, safety, export/transport rules and lifecycle.
6. Calculate low/base/high scenarios only from traceable prices and explicit quantity/contingency assumptions.

No purchases, supplier commitments, downloads, installations or paid services are authorized by these worksheets.

**ภาษาไทย:** [คำอธิบายและแนวทางภาษาไทย](README.th.md)
