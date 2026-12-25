// PUI89 Sentinel — quadruped detailed parametric layout v0.3.0
// Units mm. CONCEPT ONLY. Dimensions and link lengths illustrative; no actuator sizing/gait validation.
// Excludes narcotics/X-ray. Payload, mass, torque-speed, terrain limits and battery remain TBD.
$fn=28;
body_l=520;body_w=300;body_h=145;upper_l=190;lower_l=210;joint_d=48;foot_d=72;
assert(body_l>0 && body_w>0 && body_h>0 && upper_l>0 && lower_l>0, "Sentinel dimensions must be positive");
explode=false;gap=55;show_guards=true;show_cable=true;
module capsule_link(a,b,r){
 v=b-a;len=norm(v);
 translate(a)rotate(a=acos(v[2]/len),v=[-v[1],v[0],0])cylinder(h=len,r=r);
}
module joint(p){translate(p)sphere(d=joint_d);}
module body_shell(){
 color([.18,.22,.27])translate([-body_l/2,-body_w/2,0])cube([body_l,body_w,body_h]);
 color("silver")translate([-body_l*.22,-body_w*.28,body_h])cube([body_l*.44,body_w*.56,55]); // removable electronics lid
 for(x=[-body_l*.35,body_l*.35],y=[-body_w*.35,body_w*.35])
  color("silver")translate([x,y,body_h+55])cylinder(d=8,h=8);
}
module leg(x,y,front,left){
 hip=[x,y,body_h/2];
 knee=[x+(front?55:-55),y+(left?-65:65),body_h/2-upper_l];
 ankle=[x+(front?85:-85),y+(left?-85:85),body_h/2-upper_l-lower_l];
 translate([0,0,explode?gap:0]){
  color("dimgray")capsule_link(hip,knee,20);
  color("silver")capsule_link(knee,ankle,17);
  color("black")translate(ankle)cylinder(d=foot_d,h=24,center=true);
  color("steelblue"){joint(hip);joint(knee);}
  if(show_guards)color("orange")translate(knee)sphere(d=joint_d+16);
 }
}
module hip_mounts(){
 for(x=[-body_l*.34,body_l*.34],y=[-body_w*.50,body_w*.50]){
  color("silver")translate([x,y,body_h/2])cube([75,65,75],center=true);
 }
}
module sensor_pod(){
 color("silver")translate([body_l*.32,0,body_h+45])cylinder(d=24,h=70);
 color("black")translate([body_l*.32,0,body_h+115])sphere(d=62);
}
module protected_battery(){
 color("darkgreen")translate([-body_l*.15,-body_w*.22,body_h+8])cube([body_l*.30,body_w*.44,42]);
}
module harness_route(){
 if(show_cable)color("yellow"){
  translate([0,0,body_h+18])cube([body_l*.65,8,8],center=true);
  for(x=[-body_l*.34,body_l*.34],y=[-body_w*.50,body_w*.50])
   translate([x,y,body_h/2])cylinder(d=12,h=70);
 }
}
translate([0,0,340]) {
 body_shell();hip_mounts();sensor_pod();protected_battery();harness_route();
 for(x=[-body_l*.34,body_l*.34],side=[-1,1])leg(x,side*body_w*.55,x>0,side<0);
}
// Engineering gate: calculate joint loads, peak/continuous torque, thermal duty, fall/entrapment,
// actuator guards, battery protection, recovery procedure and foot-ground contact before hardware.
