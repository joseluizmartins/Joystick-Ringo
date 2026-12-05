// ============================================================
//  Joystick para o Ringo R-470 — v2 (imprimível sem suportes)
//  JL Martins / RetroLABS — com Luiz Pacheco
//
//  Peças (todas impressas como saem do arquivo, face plana na mesa):
//    "base"   — caixa com fundo, paredes, torres e travessa
//    "painel" — tampo inclinado com alavanca e botões (impresso deitado)
//    "faixa"  — faixa traseira com frisos (impressa deitada)
//    "etiqueta" — placa RetroLABS para o rebaixo da faixa
//    "montagem" — vista montada (só para conferência)
// ============================================================
part = "montagem";

// ---------- Dimensões gerais (mm) ----------
W        = 200;   // largura
D        = 140;   // profundidade
Hf       = 40;    // altura na frente (topo do painel)
Hr       = 56;    // altura no topo da faixa traseira
band     = 42;    // profundidade da faixa traseira
step     = 5;     // degrau painel → faixa = espessura da faixa
tp       = 4.5;   // espessura do painel
wall     = 3;     // paredes da base
floor_t  = 2.4;   // fundo da base
corner_r = 8;

// ---------- Painel ----------
recess_depth  = 1.5;
recess_margin = 18;   // margem lateral do rebaixo
recess_front  = 16;
recess_back   = 14;
recess_r      = 6;
stick_u       = 0.33;   stick_v = 0.50;
stick_hole    = 24;
plate_holes   = [83, 40];   // CONFIRA NA SUA ALAVANCA
m4            = 4.3;   m4_ck = 8.4;
btn_d         = 30;
buttons       = [ [0.64, 0.42], [0.82, 0.55] ];

// ---------- Faixa traseira ----------
ribs_pitch = 6;  ribs_w = 3;  ribs_depth = 1.2;
label_x0   = 14; label_w = 96; label_d = 1.8;

// ---------- Fixação ----------
m3_clear = 3.4;  m3_ck = 6.6;   // parafusos M3 cabeça chata nas tampas
m3_pilot = 2.6;                 // furo-piloto nas torres (autoatarraxante)
boss_d   = 8;

// ---------- Base ----------
cable_x    = 0.70;   gland_hole = 12.5;   // prensa-cabo PG7
front_text = "RetroLABS";  front_text_size = 10;  front_text_z = 17;
engrave    = 1.0;

$fn = 64;

// ============================================================
//  Geometria derivada
// ============================================================
y_band  = D - band;
slope_a = atan((Hr - step - Hf) / y_band);
Lp      = y_band / cos(slope_a) - 0.4;            // comprimento do painel
under   = tp / cos(slope_a);                        // espessura vertical do painel

panel_screws = [[9, 9], [W-9, 9], [9, Lp-9], [W-9, Lp-9]];      // coord. locais
band_screws  = [[26, y_band+band/2], [label_x0+label_w-14, y_band+band/2],
                [W-14, y_band+band/2]];

function panel_world(p) = [p[0], p[1]*cos(slope_a), Hf + p[1]*sin(slope_a)];

module footprint2d(inset=0) {
    offset(r=corner_r-inset) offset(delta=-corner_r) square([W, D]);
}
module lower_profile2d() {   // perfil lateral da base (Y,Z)
    polygon([[0,0],[D,0],[D,Hr-step],[y_band,Hr-step],
             [y_band,Hr-step-under],[0,Hf-under]]);
}
module lower_body() {
    intersection() {
        rotate([90,0,90]) linear_extrude(W, convexity=10) lower_profile2d();
        translate([0,0,-1]) linear_extrude(Hr+10, convexity=10) footprint2d();
    }
}
module teardrop2d(d) {   // furo horizontal sem suporte (ponta para cima)
    circle(d=d);
    rotate(45) square(d/2);
}

// ============================================================
//  BASE
// ============================================================
module base() {
    difference() {
        union() {
            difference() {
                lower_body();
                translate([0,0,floor_t]) linear_extrude(Hr+10, convexity=10) footprint2d(wall);
            }
            intersection() {
                lower_body();
                union() {
                    // torres do painel e da faixa
                    for (p = panel_screws) let(w = panel_world(p))
                        translate([w[0], w[1], 0]) cylinder(d=boss_d, h=Hr);
                    for (p = band_screws) translate([p[0], p[1], 0]) cylinder(d=boss_d, h=Hr);
                    // travessa que apoia a borda do painel e a frente da faixa
                    translate([0, y_band-2.5, 0]) cube([W, 5, Hr]);
                }
            }
        }
        // furos-piloto
        for (p = panel_screws) let(w = panel_world(p))
            translate([w[0], w[1], floor_t+4]) cylinder(d=m3_pilot, h=Hr);
        for (p = band_screws) translate([p[0], p[1], floor_t+4]) cylinder(d=m3_pilot, h=Hr);

        // passagens na travessa (topo em ogiva 45°, imprime sem suporte)
        for (fx = [0.3, 0.7]) translate([W*fx, y_band+5, floor_t]) rotate([90,0,0])
            linear_extrude(10, convexity=4)
                polygon([[-15,0],[15,0],[15,14],[0,29],[-15,14]]);

        // saída do cabo
        translate([W*cable_x, D+1, 24]) rotate([90,0,0])
            linear_extrude(wall+6, convexity=4) teardrop2d(gland_hole);

        // frisos laterais (perfil em losango, 45°)
        for (z = [Hr-step-7, Hr-step-13, Hr-step-19]) for (x = [0, W])
            translate([x, y_band+4, z]) rotate([-90,0,0])
                linear_extrude(band-12, convexity=4) rotate(45) square(1.7, center=true);

        // gravação frontal
        if (front_text != "")
            translate([W/2, engrave, front_text_z]) rotate([90,0,0])
                linear_extrude(engrave+1, convexity=10)
                    text(front_text, size=front_text_size,
                         font="Liberation Sans:style=Bold", halign="center", valign="center");
    }
}

// ============================================================
//  PAINEL (coordenadas locais: plano, face superior em z = tp)
// ============================================================
module panel_flat() {
    difference() {
        linear_extrude(tp, convexity=10)
            intersection() { square([W, Lp]); footprint2d(); }
        // rebaixo (moldura do "teclado")
        translate([recess_margin, recess_front, tp-recess_depth])
            linear_extrude(5, convexity=4)
                offset(r=recess_r) offset(delta=-recess_r)
                    square([W-2*recess_margin, Lp-recess_front-recess_back]);
        // alavanca
        translate([W*stick_u, Lp*stick_v, 0]) {
            translate([0,0,-1]) cylinder(d=stick_hole, h=tp+2);
            for (sx=[-1,1], sy=[-1,1]) translate([sx*plate_holes[0]/2, sy*plate_holes[1]/2, 0]) {
                translate([0,0,-1]) cylinder(d=m4, h=tp+2);
                translate([0,0,tp-recess_depth-2.05]) cylinder(d1=m4, d2=m4_ck, h=2.06);
            }
        }
        // botões
        for (b = buttons) translate([W*b[0], Lp*b[1], -1]) cylinder(d=btn_d, h=tp+2);
        // parafusos M3 escareados
        for (p = panel_screws) translate([p[0], p[1], 0]) {
            translate([0,0,-1]) cylinder(d=m3_clear, h=tp+2);
            translate([0,0,tp-1.65]) cylinder(d1=m3_clear, d2=m3_ck, h=1.66);
        }
    }
}

// ============================================================
//  FAIXA TRASEIRA (coordenadas locais: plano, face superior em z = step)
// ============================================================
module band_flat() {
    difference() {
        linear_extrude(step, convexity=10)
            intersection() { translate([0, y_band]) square([W, band]); footprint2d(); }
        for (y = [y_band+5 : ribs_pitch : D-5])
            translate([wall+4, y, step-ribs_depth]) cube([W-2*wall-8, ribs_w, 5]);
        translate([label_x0, y_band+6, step-label_d]) cube([label_w, band-14, 5]);
        for (p = band_screws) translate([p[0], p[1], 0]) {
            translate([0,0,-1]) cylinder(d=m3_clear, h=step+2);
            // escareado a partir da superfície local (dentro do rebaixo da etiqueta, se for o caso)
            in_label = p[0] > label_x0 && p[0] < label_x0+label_w;
            top = in_label ? step-label_d : step;
            translate([0,0,top-1.65]) cylinder(d1=m3_clear, d2=m3_ck, h=1.66);
        }
    }
}

// ============================================================
//  ETIQUETA
// ============================================================
label_style = "completa";   // "completa" (RetroLABS + JOYSTICK) ou "retrolabs" (só RetroLABS)
label_svg = "";  label_svg_size = [80, 18];  label_engrave = 0.8;
module label() {
    lw = label_w-0.6; ld = band-14-0.6;
    difference() {
        cube([lw, ld, label_d]);
        translate([0,0,label_d-label_engrave]) linear_extrude(label_engrave+1, convexity=10) {
            if (label_svg != "")
                translate([lw/2, ld/2]) resize(label_svg_size, auto=true) import(label_svg, center=true);
            else if (label_style == "retrolabs") {
                translate([lw/2, ld/2]) resize([lw-12, 0], auto=true)
                    text("RetroLABS", size=12, font="Liberation Sans:style=Bold",
                         halign="center", valign="center");
            }
            else {
                translate([lw/2, ld*0.58]) text("RetroLABS", size=10,
                    font="Liberation Sans:style=Bold", halign="center", valign="center");
                translate([lw/2, ld*0.2]) text("JOYSTICK", size=4.5,
                    font="Liberation Sans", spacing=1.3, halign="center", valign="center");
            }
        }
    }
}

// ============================================================
if (part == "base")     base();
if (part == "painel")   panel_flat();
if (part == "faixa")    translate([0, -y_band, 0]) band_flat();
if (part == "etiqueta") label();
if (part == "montagem") {
    color("#d9d2bd") base();
    color("#efe9d6") translate([0,0,Hf]) rotate([slope_a,0,0]) translate([0,0,-tp]) panel_flat();
    color("#efe9d6") translate([0,0,Hr-step]) band_flat();
    color("#1a1a1a") translate([label_x0+0.3, y_band+6.3, Hr-label_d]) label();
}
if (part == "explodida") {
    color("#d9d2bd") base();
    color("#efe9d6") translate([0,0,Hf+35]) rotate([slope_a,0,0]) translate([0,0,-tp]) panel_flat();
    color("#e6dfca") translate([0,0,Hr-step+60]) band_flat();
    color("#1a1a1a") translate([label_x0+0.3, y_band+6.3, Hr-label_d+80]) label();
}
