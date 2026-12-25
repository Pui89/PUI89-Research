// PUI89 AI HOME — detailed parametric layout assembly v0.3.0
// Units mm. CONCEPT ONLY: no manufacturing dimensions, ratings or validated safety.
// Target envelope: W 250-280, L 300-330, H 300-350; complete mass 4-6 kg, ceiling 10 kg.
// Four-wheel indoor mobility. Payload, speed, braking, traction and battery TBD.
// Set exploded=true to separate serviceable modules for visual inspection.
$fn=36;
W=265; L=315; H=325; // target-range midpoints for visual layout only
assert(W>=250 && W<=280 && L>=300 && L<=330 && H>=300 && H<=350, "AI HOME envelope outside approved target ranges");
base_z=58; wall=3; wheel_d=58; wheel_w=22; wheel_x=16; wheel_y=68;
exploded=false; show_shell=true; show_cable_route=true; show_fasteners=true;
explode_gap=24;
module rounded_block(x,y,z,r=8) { minkowski(){cube([x-2*r,y-2*r,z-2*r]); cylinder(r=r,h=0.01); } }
module screw_boss(x,y,z=base_z) { translate([x,y,z]) difference(){cylinder(d=10,h=12);translate([0,0,-1])cylinder(d=3.2,h=14);} }
module fastener(x,y,z) { if(show_fasteners) translate([x,y,z]) color("silver") cylinder(d=3,h=5); }
module chassis_tray() {
 color("dimgray") difference(){
  translate([wall,wall,12]) cube([W-2*wall,L-2*wall,base_z]);
  translate([wall+4,wall+4,18]) cube([W-2*wall-8,L-2*wall-8,base_z]);
 }
 for(x=[18,W-18],y=[18,L-18]) screw_boss(x,y);
}
module wheel_module(x,y) {
 translate([x,y,wheel_d/2]) {
  color("black") rotate([90,0,0]) cylinder(d=wheel_d,h=wheel_w,center=true);
  color("silver") translate([0,0,wheel_d/2]) cube([30,30,38],center=true); // motor/gearbox envelope placeholder
  color("orange") translate([0,0,wheel_d/2+20]) cube([34,34,8],center=true); // guard placeholder
 }
}
module battery_drawer() {
 translate([0,0,exploded?explode_gap:0]) {
  color("darkgreen") translate([W*.28,L*.28,base_z+18]) cube([W*.44,L*.30,48]);
  color("silver") translate([W*.25,L*.26,base_z+14]) cube([W*.50,L*.34,5]); // removable tray
  for(x=[W*.28,W*.72],y=[L*.28,L*.58]) fastener(x,y,base_z+16);
 }
}
module compute_service_bay() {
 translate([0,0,exploded?2*explode_gap:0]) {
  color("steelblue") translate([W*.28,L*.68,base_z+18]) cube([W*.44,52,28]);
  color("silver") translate([W*.26,L*.66,base_z+13]) cube([W*.48,60,4]);
 }
}
module sensor_head_and_mast() {
 color("silver") translate([W/2,L*.82,base_z+12]) cylinder(d=12,h=H-base_z-35);
 color("black") translate([W/2,L*.82,H-28]) cube([42,24,18],center=true);
}
module shell_panels() {
 if(show_shell) {
  color([.82,.84,.86,.22]) difference(){
   translate([0,0,base_z+12]) cube([W,L,H-base_z-12]);
   translate([wall,wall,base_z+12+wall]) cube([W-2*wall,L-2*wall,H-base_z-12-2*wall]);
  }
  // removable top service cover
  color([.65,.68,.72,.65]) translate([wall,wall,exploded?H+explode_gap:H-8]) cube([W-2*wall,L-2*wall,6]);
 }
}
module cable_corridor() {
 if(show_cable_route) color("yellow") {
  translate([W*.12,L*.12,base_z+9]) cube([8,L*.68,8]);
  translate([W*.12,L*.78,base_z+9]) cube([W*.76,8,8]);
 }
}
module bumpers() {
 color("orange") translate([W/2,5,base_z+8]) cube([W*.65,10,22],center=true);
 color("orange") translate([W/2,L-5,base_z+8]) cube([W*.65,10,22],center=true);
}
chassis_tray(); bumpers();
for(x=[wheel_d/2+3,W-wheel_d/2-3],y=[wheel_y,L-wheel_y]) wheel_module(x,y);
battery_drawer(); compute_service_bay(); sensor_head_and_mast(); shell_panels(); cable_corridor();
// Design review: verify wheel sweep, tip margin, braking, battery enclosure, heat, pinch zones,
// ingress, fastener retention and service clearances before detailed engineering release.
