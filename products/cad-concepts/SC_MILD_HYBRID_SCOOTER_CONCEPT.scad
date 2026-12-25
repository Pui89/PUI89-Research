// PUI89 AI Step-Through Scooter — petrol-primary mild-hybrid with electric assist
// Revision 0.1.0 | Units: mm
// STATUS: CONCEPT ONLY. Dimensions and powertrain volumes are illustrative.
// Petrol remains primary propulsion; electric motor is assist only.
// Brake, chassis, battery, motor, engine and regulatory requirements remain TBD.

$fn=32;
wheelbase=1320; // ILLUSTRATIVE ONLY
wheel_d=500; // ILLUSTRATIVE
wheel_w=90;
deck_h=360; // ILLUSTRATIVE
seat_h=760; // ILLUSTRATIVE
module wheel(x) {
    translate([x,0,wheel_d/2]) rotate([90,0,0])
        color("black") cylinder(d=wheel_d,h=wheel_w,center=true);
}
module frame() {
    color("dimgray") {
        // Simplified step-through frame envelope, not a structural frame.
        hull() {
            translate([250,-55,deck_h]) cube([wheelbase-450,110,90]);
            translate([wheelbase*0.52,-45,seat_h-180]) cube([180,90,100]);
        }
        translate([wheelbase*0.55,-40,seat_h-100])
            cube([100,80,seat_h-deck_h]);
    }
}
module seat() {
    color("black") translate([wheelbase*0.60,0,seat_h])
        cube([390,300,75],center=true);
}
module petrol_primary_volume() {
    // Placeholder for engine/fuel system packaging; no engine selected.
    color("silver") translate([wheelbase*0.58,0,deck_h+40])
        cube([340,260,250],center=true);
}
module electric_assist_volume() {
    // Placeholder for assist motor/controller; exact topology TBD.
    color("steelblue") translate([wheelbase*0.72,0,wheel_d+45])
        cube([180,180,120],center=true);
}
module battery_volume() {
    // Battery chemistry, voltage, capacity, enclosure and BMS TBD.
    color("darkgreen") translate([wheelbase*0.43,0,deck_h+30])
        cube([230,160,150],center=true);
}
module handlebar() {
    color("silver") {
        translate([220,0,seat_h-110]) cylinder(d=28,h=260,center=true);
        translate([220,0,seat_h+20]) rotate([0,90,0])
            cylinder(d=28,h=620,center=true);
    }
}
wheel(0); wheel(wheelbase); frame(); seat();
petrol_primary_volume(); electric_assist_volume(); battery_volume(); handlebar();
