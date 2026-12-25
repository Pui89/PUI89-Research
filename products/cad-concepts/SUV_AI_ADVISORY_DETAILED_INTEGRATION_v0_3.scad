// PUI89 AI Global SUV — detailed advisory integration layout v0.3.0
// Units mm. Vehicle body is generic visual envelope, not a vehicle design.
// Advisory only: no steering/braking/propulsion actuation or autonomous-driving claim.
$fn=32;
vehicle_l=4700;vehicle_w=1900;vehicle_h=1750;wheel_d=720;
assert(vehicle_l>0 && vehicle_w>0 && vehicle_h>0 && wheel_d>0, "SUV envelope dimensions must be positive");
show_cable=true;show_ecu=true;show_hmi=true;show_sensor_fov=false;
module body_envelope(){
 color([.35,.42,.5,.32])translate([0,0,wheel_d*.62])
 hull(){
  translate([250,-vehicle_w/2,0])cube([vehicle_l-500,vehicle_w,vehicle_h*.36]);
  translate([1050,-vehicle_w*.41,vehicle_h*.30])cube([vehicle_l-2100,vehicle_w*.82,vehicle_h*.45]);
 }
}
module wheel(x,y){
 translate([x,y,wheel_d/2])rotate([90,0,0])color("black")cylinder(d=wheel_d,h=210,center=true);
}
module sensor_mount(x,y,z,d=55){
 color("silver")translate([x,y,z])cylinder(d=d+24,h=28,center=true);
 color("red")translate([x,y,z+18])sphere(d=d);
}
module ecu_mount(){
 if(show_ecu){
  color("silver")translate([vehicle_l*.42,-vehicle_w*.25,vehicle_h*.8])cube([300,220,12]);
  color("steelblue")translate([vehicle_l*.42,-vehicle_w*.25,vehicle_h*.8+12])cube([260,180,70]);
 }
}
module hmi_mount(){
 if(show_hmi)color("cyan")translate([vehicle_l*.34,-vehicle_w*.18,vehicle_h*.88])cube([260,22,120]);
}
module harness_trunk(){
 if(show_cable)color("yellow"){
  translate([vehicle_l*.15,0,vehicle_h*.74])cube([vehicle_l*.70,10,10]);
  translate([vehicle_l*.50,0,vehicle_h*.74])cube([10,vehicle_w*.55,10],center=true);
 }
}
module fov_marker(x,y,z){
 if(show_sensor_fov)color([1,.3,.1,.15])translate([x,y,z])rotate([0,90,0])cylinder(d1=20,d2=500,h=800);
}
body_envelope();
for(x=[900,vehicle_l-900],y=[-vehicle_w/2-70,vehicle_w/2+70])wheel(x,y);
sensor_mount(vehicle_l*.92,0,vehicle_h*.95,70); // forward camera/radar location placeholder
sensor_mount(vehicle_l*.50,0,vehicle_h*1.10,45); // roof IMU reference
sensor_mount(vehicle_l*.10,0,vehicle_h*.95,55); // rear camera reference
ecu_mount();hmi_mount();harness_trunk();
fov_marker(vehicle_l*.92,0,vehicle_h*.95);
// Integration gate: establish vehicle-specific interfaces, timestamps, calibration, EMC, driver
// distraction, cybersecurity and regulatory scope. Physically isolate advisory system from controls.
