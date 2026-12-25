// PUI89 Sentinel All-Terrain Inspection Robot Dog
// Revision 0.1.0 | Units: mm
// STATUS: CONCEPT ONLY. No gait, actuator, load or terrain capability validated.
// Excludes legacy narcotics/X-ray functions. Dimensions below are illustrative placeholders.

$fn=28;
body_l=520; // ILLUSTRATIVE ONLY — no approved envelope
body_w=300; // ILLUSTRATIVE ONLY
body_h=145; // ILLUSTRATIVE ONLY
leg_upper=190; // ILLUSTRATIVE link length placeholder
leg_lower=210; // ILLUSTRATIVE link length placeholder
joint_d=48; // visual placeholder, not actuator sizing
foot_d=72;

module link_between(a,b,r) {
    v=b-a;
    len=norm(v);
    translate(a)
        rotate(a=acos(v[2]/len),v=[-v[1],v[0],0])
            cylinder(h=len,r=r,center=false);
}
module joint(p) {
    translate(p) sphere(d=joint_d);
}
module leg(x,y,front=true,left=true) {
    hip=[x,y,body_h/2];
    knee=[x+(front?55:-55),y+(left? -65:65),body_h/2-leg_upper];
    ankle=[x+(front?85:-85),y+(left? -85:85),body_h/2-leg_upper-leg_lower];
    color("dimgray") link_between(hip,knee,20);
    color("silver") link_between(knee,ankle,17);
    color("black") translate(ankle) cylinder(d=foot_d,h=24,center=true);
    color("steelblue") { joint(hip); joint(knee); }
}
module body() {
    color([0.18,0.22,0.27]) translate([-body_l/2,-body_w/2,0])
        cube([body_l,body_w,body_h]);
    // Protected payload/compute volume — contents unspecified.
    color("steelblue") translate([-body_l*0.22,-body_w*0.28,body_h])
        cube([body_l*0.44,body_w*0.56,55]);
}
module sensor_head() {
    color("silver") translate([body_l*0.32,0,body_h+45]) cylinder(d=24,h=70);
    color("black") translate([body_l*0.32,0,body_h+115]) sphere(d=62);
}
body();
for (x=[-body_l*0.34,body_l*0.34])
    for (side=[-1,1])
        leg(x,side*body_w*0.55,x>0,side<0);
sensor_head();
