// Render de montagem — Joystick RetroLABS para o Ringo R-470, v1.8
// Peças impressas importadas dos STLs; alavanca, botões e cabo são representações genéricas.
$fn = 72;
STL = "../stl/";   // caminho relativo a hardware/fonte/

module stick() {
  translate([0, -11, 12.5]) {
    color("#1e1e1e") import(str(STL, "C64_Joystick_Flange_41mm_print.stl"));
    color("#c8c8c8") cylinder(d = 8, h = 34);
    color("#b3121b") translate([0, 0, 34 + 14]) sphere(d = 35);
  }
}
module button(x, y) {
  translate([x, y, 12.5]) {
    color("#b3121b") cylinder(d = 33, h = 2.6);
    color("#c9161f") translate([0, 0, 2.6]) cylinder(d1 = 24, d2 = 22.5, h = 3.2);
    color("#d81b25") translate([0, 0, 5.8]) scale([1, 1, 0.18]) sphere(d = 22.5);
  }
}
module cable() {
  color("#2b2b2b") translate([0, 59, -13.5]) rotate([-90, 0, 0]) {
    cylinder(d = 6.6, h = 8);                       // passa-fio
    translate([0, 0, 8]) cylinder(d = 5.5, h = 30);  // cabo manga
  }
}

color("#ece6d3") // casco: STL de impressão virado de volta (180° em Y) e com o topo em z = 12,5
rotate([0, 180, 0]) translate([0, 0, -12.5]) import(str(STL, "C64_Joystick_Top_Ringo_print.stl"));
color("#ece6d3") translate([0, 0, -32.5]) import(str(STL, "C64_Joystick_Bottom_RetroLABS_print.stl"));
stick();
button(-27.9, 39.9);
button(27.9, 39.9);
cable();
