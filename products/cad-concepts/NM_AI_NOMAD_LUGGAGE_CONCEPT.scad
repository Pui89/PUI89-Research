// PUI89 AI NOMAD — existing four-wheel luggage assistant
// Revision 0.1.0 | Units: mm
// STATUS: CONCEPT ONLY. All dimensions are illustrative placeholders.
// Payload, drop rating, wheel loads, battery, runtime and thermal limits TBD.
// This does not define a new "AI NOMAD 2027" product.

$fn=32;
case_w=360; // ILLUSTRATIVE ONLY
case_d=240; // ILLUSTRATIVE ONLY
case_h=540; // ILLUSTRATIVE ONLY
shell_t=4;
wheel_d=62; // ILLUSTRATIVE placeholder
handle_h=430; // extended-handle visual placeholder

module shell() {
    color([0.24,0.28,0.33,0.75])
    difference() {
        translate([0,0,wheel_d/2]) cube([case_w,case_d,case_h]);
        translate([shell_t,shell_t,wheel_d/2+shell_t])
            cube([case_w-2*shell_t,case_d-2*shell_t,case_h]);
    }
}
module wheels() {
    for (x=[38,case_w-38])
        for (y=[-12,case_d+12])
            translate([x,y,wheel_d/2]) rotate([90,0,0])
                color("black") cylinder(d=wheel_d,h=28,center=true);
}
module handle() {
    color("silver") {
        translate([case_w/2,case_d/2,case_h+wheel_d/2])
            cube([18,18,handle_h],center=true);
        translate([case_w/2,case_d/2,case_h+wheel_d/2+handle_h/2])
            cube([190,24,22],center=true);
    }
}
module electronics_bay() {
    // Compute, sensor and power envelope only; no parts selected.
    color("steelblue") translate([case_w*0.28,case_d*0.18,wheel_d/2+case_h*0.55])
        cube([case_w*0.44,case_d*0.64,85]);
}
module thermal_path() {
    // Schematic air/heat-exchange path; not a validated cooling duct.
    color("orange") translate([case_w/2,case_d-8,wheel_d/2+case_h*0.62])
        cube([100,16,36],center=true);
}
shell(); wheels(); handle(); electronics_bay(); thermal_path();
