// PUI89 AI Step-Through Scooter — detailed mild-hybrid layout v0.3.0
// Petrol-primary with electric assist. Units mm. CONCEPT ONLY; dimensions illustrative.
// No engine, motor, battery, brake, frame rating or homologation is selected/validated.
$fn=32;
wheelbase=1320;wheel_d=500;wheel_w=90;deck_h=360;seat_h=760;
explode=false;gap=45;show_guards=true;show_cable=true;
assert(wheelbase>0 && wheel_d>0 && wheel_w>0 && deck_h>0 && seat_h>0, "Scooter concept dimensions must be positive");
module wheel(x){
 translate([x,0,wheel_d/2])rotate([90,0,0])color("black")cylinder(d=wheel_d,h=wheel_w,center=true);
}
module frame_spine(){
 color("dimgray")hull(){
  translate([250,-55,deck_h])cube([wheelbase-450,110,90]);
  translate([wheelbase*.52,-45,seat_h-180])cube([180,90,100]);
 }
 color("silver")translate([wheelbase*.55,-40,seat_h-100])cube([100,80,seat_h-deck_h]);
}
module footboard(){
 color([.22,.24,.26])translate([wheelbase*.22,-115,deck_h-22])cube([wheelbase*.50,230,32]);
}
module seat_assembly(){
 color("black")translate([wheelbase*.60,0,seat_h])cube([390,300,75],center=true);
 color("silver")translate([wheelbase*.60,0,seat_h-65])cube([70,70,110],center=true);
}
module petrol_primary_volume(){
 translate([0,0,explode?gap:0])color("silver")translate([wheelbase*.58,0,deck_h+40])cube([340,260,250],center=true);
}
module electric_assist_volume(){
 translate([0,0,explode?2*gap:0])color("steelblue")translate([wheelbase*.72,0,wheel_d+45])cube([180,180,120],center=true);
}
module battery_enclosure(){
 translate([0,0,explode?3*gap:0]){
  color("darkgreen")translate([wheelbase*.43,0,deck_h+30])cube([230,160,150],center=true);
  if(show_guards)color("orange")translate([wheelbase*.43,0,deck_h+30])cube([250,180,12],center=true);
 }
}
module brake_envelopes(){
 // Visual markers only; front/rear brake design and ratings TBD.
 color("orange")for(x=[0,wheelbase])translate([x,0,wheel_d/2])rotate([90,0,0])cylinder(d=170,h=8,center=true);
}
module handlebar(){
 color("silver"){
  translate([220,0,seat_h-110])cylinder(d=28,h=260,center=true);
  translate([220,0,seat_h+20])rotate([0,90,0])cylinder(d=28,h=620,center=true);
 }
}
module harness_route(){
 if(show_cable)color("yellow"){
  translate([wheelbase*.25,0,deck_h+15])cube([wheelbase*.45,8,8]);
  translate([wheelbase*.68,0,wheel_d+20])cube([8,8,deck_h*.35]);
 }
}
wheel(0);wheel(wheelbase);frame_spine();footboard();seat_assembly();
petrol_primary_volume();electric_assist_volume();battery_enclosure();brake_envelopes();handlebar();harness_route();
// Engineering gate: verify frame stress/fatigue, braking, stability, thermal/flammable separation,
// electrical isolation, battery protection, rider ergonomics and market-specific vehicle approval.
