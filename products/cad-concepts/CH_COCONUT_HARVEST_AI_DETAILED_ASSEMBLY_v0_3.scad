// Coconut Harvest AI — detailed parametric architecture layout v0.3.0
// Units mm. CONCEPT ONLY. Dimensions are illustrative placeholders.
// End effector is a non-functional guarded tool envelope; no cutter/blade geometry.
// Reach, payload, tree envelope, loads, stability, anchoring and emergency recovery TBD.
$fn=32;
platform_l=1100; platform_w=850; deck_h=260; mast_h=1550; boom_l=900;
mast_d=110; boom_d=75; joint_d=100; show_exploded=false; show_cable=true; show_guards=true;
assert(platform_l>0 && platform_w>0 && deck_h>0 && mast_h>0 && boom_l>0, "Coconut concept dimensions must be positive");
gap=80;
module plate(x,y,z,t=8){translate([-x/2,-y/2,z])cube([x,y,t]);}
module bolt(x,y,z){translate([x,y,z])color("silver")cylinder(d=8,h=10);}
module base_platform(){
 color("dimgray")translate([-platform_l/2,-platform_w/2,0])cube([platform_l,platform_w,deck_h]);
 color("silver")plate(platform_l*.72,platform_w*.72,deck_h,35);
 for(x=[-platform_l*.34,platform_l*.34],y=[-platform_w*.34,platform_w*.34]){
  color("silver")translate([x,y,0])cylinder(d=75,h=deck_h);
  bolt(x,y,deck_h+35);
 }
}
module mast_bearing(){
 color("orange")translate([0,0,deck_h+35])cylinder(d=180,h=45);
 color("silver")translate([0,0,deck_h+80])cylinder(d=mast_d,h=mast_h);
}
module boom_assembly(){
 translate([0,0,show_exploded?gap:0]){
  color("silver")translate([0,0,deck_h+mast_h])rotate([0,55,0])translate([0,0,boom_l/2])cylinder(d=boom_d,h=boom_l,center=true);
  color("steelblue")translate([boom_l*.37,0,deck_h+mast_h+boom_l*.30])sphere(d=joint_d);
  if(show_guards)color("orange")translate([boom_l*.74,0,deck_h+mast_h+boom_l*.48])sphere(d=140); // tool guard envelope only
 }
}
module sensor_pole(){
 color("black")translate([-platform_l*.32,0,deck_h+420])cube([80,80,840],center=true);
 color("red")translate([-platform_l*.32,0,deck_h+850])sphere(d=65);
}
module stabiliser_feet(){
 for(x=[-platform_l*.46,platform_l*.46],y=[-platform_w*.46,platform_w*.46]){
  color("silver")translate([x,y,deck_h-30])cylinder(d=36,h=120);
  color("orange")translate([x,y,deck_h-40])cylinder(d=130,h=20);
 }
}
module cable_route(){
 if(show_cable)color("yellow"){
  translate([0,0,deck_h+mast_h*.35])rotate([0,90,0])cylinder(d=18,h=90,center=true);
  translate([boom_l*.35,0,deck_h+mast_h+boom_l*.25])rotate([0,55,0])cylinder(d=14,h=boom_l*.7,center=true);
 }
}
base_platform(); mast_bearing(); boom_assembly(); sensor_pole(); stabiliser_feet(); cable_route();
// Engineering gate: calculate overturning under worst-case reach/load/wind/slope, verify anchoring,
// guarding, exclusion zone, stop circuit, manual recovery, fatigue and dropped-object risks.
