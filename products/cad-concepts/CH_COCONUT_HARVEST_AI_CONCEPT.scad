// PUI89 Coconut Harvest AI — harvesting system concept envelope
// Revision 0.1.0 | Units: mm
// STATUS: CONCEPT ONLY. Platform/mobility and all dimensions are illustrative.
// End-effector is a non-functional placeholder; no cutting tool is designed.
// Reach, payload, stability, loads, anchoring and operating envelope are TBD.

$fn=28;
platform_l=1100; // ILLUSTRATIVE placeholder
platform_w=850; // ILLUSTRATIVE placeholder
platform_h=260; // ILLUSTRATIVE placeholder
mast_h=1550; // ILLUSTRATIVE reach-study placeholder
boom_l=900; // ILLUSTRATIVE reach-study placeholder
module platform() {
    color("dimgray") translate([-platform_l/2,-platform_w/2,0])
        cube([platform_l,platform_w,platform_h]);
}
module support_frame() {
    color("silver") {
        translate([-platform_l*0.36,-platform_w*0.36,platform_h])
            cube([platform_l*0.72,platform_w*0.72,45]);
        for (x=[-platform_l*0.34,platform_l*0.34])
            for (y=[-platform_w*0.34,platform_w*0.34])
                translate([x,y,0]) cylinder(d=75,h=platform_h);
    }
}
module mast_and_boom() {
    color("silver") {
        translate([0,0,platform_h+mast_h/2])
            cylinder(d=110,h=mast_h,center=true);
        translate([0,0,platform_h+mast_h])
            rotate([0,55,0]) translate([0,0,boom_l/2])
                cylinder(d=75,h=boom_l,center=true);
    }
    color("steelblue") translate([boom_l*0.37,0,platform_h+mast_h+boom_l*0.30])
        sphere(d=95); // schematic articulation joint
}
module sensor_mast() {
    color("black") translate([-platform_l*0.32,0,platform_h+420])
        cube([80,80,840],center=true);
    color("red") translate([-platform_l*0.32,0,platform_h+850])
        sphere(d=65);
}
module end_effector_placeholder() {
    // Visual marker only — no blade, cutter, gripper or powered tool geometry.
    color("orange") translate([boom_l*0.74,0,platform_h+mast_h+boom_l*0.48])
        cube([130,130,130],center=true);
}
platform(); support_frame(); mast_and_boom(); sensor_mast(); end_effector_placeholder();
