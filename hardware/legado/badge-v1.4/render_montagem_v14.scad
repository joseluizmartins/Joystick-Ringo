$fn=72;
show_parts = true;
module stick() {   // alavanca de bola (representação genérica)
  translate([0,-11,12.5]) {
    color("#1e1e1e") translate([0,0,0.6]) import("flange.stl");
    color("#c8c8c8") cylinder(d=8, h=32);
    color("#1e1e1e") translate([0,0,6]) cylinder(d=14, h=2.5);        // guarda-pó
    color("#b3121b") translate([0,0,32+14]) sphere(d=35);
  }
}
module button(x,y) {   // botão 30 mm (representação genérica)
  translate([x,y,12.5]) {
    color("#b3121b") cylinder(d=33, h=2.6);
    color("#c9161f") translate([0,0,2.6]) cylinder(d1=24, d2=22.5, h=3.2);
    color("#d81b25") translate([0,0,5.8]) scale([1,1,0.18]) sphere(d=22.5);
  }
}
color("#ece6d3") import("top_ringo_badge_model.stl");
color("#3a3a3a") translate([0,0,-32.5]) import("C64_Joystick_Bottom_RetroLABS_print.stl", convexity=6);
stick(); button(-27.9,39.9); button(27.9,39.9);
translate([18,-38.5,12.5-1.2]) { color("#2b2b2b") import("badge_base.stl"); color("#f2f2f2") import("badge_letters.stl"); }
