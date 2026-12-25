// PUI89 AI HOME — parametric concept assembly
// Revision 0.1.0 | Units: mm
// STATUS: CONCEPT ONLY. Not fabrication CAD, not dimensionally validated.
// Approved target envelope: W 250–280, L 300–330, H 300–350 mm.
// Display defaults use range midpoints: 265 x 315 x 325 mm.
// Complete mass target 4–6 kg; maximum design ceiling 10 kg.
// Payload TBD. Four-wheel indoor mobility. No face identification.

$fn = 32;
show_sensor_heads = true;
show_shell = true;
show_internal_layout = true;

W = 265; // target midpoint, mm; permitted target 250–280
L = 315; // target midpoint, mm; permitted target 300–330
H = 325; // target midpoint, mm; permitted target 300–350
base_h = 58; // schematic layout value only
wheel_d = 58; // schematic placeholder; traction/braking not validated
wheel_w = 22;
wall = 3; // schematic enclosure thickness only

module wheel(x,y,z) {
    translate([x,y,z]) rotate([90,0,0])
        cylinder(d=wheel_d,h=wheel_w,center=true);
}
module chassis() {
    color("dimgray") translate([wall,wall,12])
        cube([W-2*wall,L-2*wall,base_h]);
}
module shell() {
    color([0.82,0.84,0.86,0.28])
    difference() {
        translate([0,0,base_h+12]) cube([W,L,H-base_h-12]);
        translate([wall,wall,base_h+12+wall])
            cube([W-2*wall,L-2*wall,H-base_h-12-wall]);
    }
}
module drive_layout() {
    // Four wheel locations are schematic; independent steering/drive choice TBD.
    for (x=[-wheel_w/2,W+wheel_w/2])
        for (y=[70,L-70])
            wheel(x,y,35);
}
module battery_volume() {
    // Placeholder only: chemistry, capacity, BMS and protection architecture TBD.
    color("darkgreen") translate([W*0.28,L*0.32,base_h+15])
        cube([W*0.44,L*0.28,48]);
}
module compute_volume() {
    color("steelblue") translate([W*0.28,L*0.68,base_h+15])
        cube([W*0.44,55,28]);
}
module sensor_mast() {
    color("silver") translate([W/2,L*0.82,base_h+12])
        cylinder(d=12,h=H-base_h-35);
    if (show_sensor_heads)
        color("black") translate([W/2,L*0.82,H-28])
            cube([42,24,18],center=true);
}
module bumper() {
    color("orange") translate([W/2,5,base_h+8])
        cube([W*0.65,10,22],center=true);
    color("orange") translate([W/2,L-5,base_h+8])
        cube([W*0.65,10,22],center=true);
}
module assembly() {
    chassis();
    drive_layout();
    bumper();
    if (show_internal_layout) {
        battery_volume();
        compute_volume();
    }
    if (show_shell) shell();
    sensor_mast();
}
assembly();
