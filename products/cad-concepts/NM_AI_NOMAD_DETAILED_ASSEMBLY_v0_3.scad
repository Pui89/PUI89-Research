// PUI89 AI NOMAD — existing luggage assistant detailed layout v0.3.0
// Units mm. CONCEPT ONLY; dimensions illustrative. No "AI NOMAD 2027" product.
// Payload, handle loads, wheel rating, drop rating, battery and cooling capacity TBD.
$fn=32;
case_w=360;case_d=240;case_h=540;wall=4;wheel_d=62;explode=false;gap=35;
show_shell=true;show_cable=true;show_service_panel=true;
assert(case_w>0 && case_d>0 && case_h>0 && wheel_d>0, "AI NOMAD concept dimensions must be positive");
module wheel_unit(x,y){
 translate([x,y,wheel_d/2]){
  color("black")rotate([90,0,0])cylinder(d=wheel_d,h=28,center=true);
  color("silver")translate([0,0,30])cube([48,38,50],center=true); // hub/mount envelope
  color("orange")translate([0,0,57])cube([54,42,7],center=true); // guard
 }
}
module inner_frame(){
 color("silver")difference(){
  translate([wall,wall,wheel_d/2])cube([case_w-2*wall,case_d-2*wall,case_h]);
  translate([wall+5,wall+5,wheel_d/2+5])cube([case_w-2*wall-10,case_d-2*wall-10,case_h-10]);
 }
 for(x=[28,case_w-28],y=[28,case_d-28])
  color("silver")translate([x,y,wheel_d/2+case_h-12])cylinder(d=9,h=12);
}
module shell_panels(){
 if(show_shell)color([.24,.28,.33,.24])difference(){
  translate([0,0,wheel_d/2])cube([case_w,case_d,case_h]);
  translate([wall,wall,wheel_d/2+wall])cube([case_w-2*wall,case_d-2*wall,case_h]);
 }
 if(show_service_panel)color([.65,.68,.72,.7])translate([case_w/2,case_d/2,explode?wheel_d/2+case_h+gap:wheel_d/2+case_h-4])cube([case_w*.72,case_d*.68,6],center=true);
}
module handle_rails(){
 color("silver")for(x=[case_w*.36,case_w*.64])
  translate([x,case_d/2,case_h+wheel_d/2+210])cylinder(d=14,h=420,center=true);
 color("silver")translate([case_w/2,case_d/2,case_h+wheel_d/2+420])cube([190,24,22],center=true);
}
module electronics_drawer(){
 translate([0,0,explode?gap:0]){
  color("steelblue")translate([case_w*.28,case_d*.18,wheel_d/2+case_h*.52])cube([case_w*.44,case_d*.64,75]);
  color("darkgreen")translate([case_w*.32,case_d*.2,wheel_d/2+case_h*.30])cube([case_w*.36,case_d*.60,70]); // battery envelope
 }
}
module thermal_duct(){
 color("orange")translate([case_w/2,case_d-10,wheel_d/2+case_h*.62])cube([100,20,36],center=true);
}
module cable_channel(){
 if(show_cable)color("yellow")translate([case_w*.12,case_d*.12,wheel_d/2+case_h*.48])cube([8,case_d*.76,8]);
}
inner_frame();shell_panels();
for(x=[38,case_w-38],y=[-12,case_d+12])wheel_unit(x,y);
handle_rails();electronics_drawer();thermal_duct();cable_channel();
// Engineering gate: handle pull/fatigue, wheel shock, drop, tip, ingress, heat, cooling and battery
// protection must be calculated and tested; impact detection is not damage diagnosis.
