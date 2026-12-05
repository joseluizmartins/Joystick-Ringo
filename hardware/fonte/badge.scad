// Badge RetroLABS v1.4 — cápsula externa; "LABS" dentro de fio retangular
use <logo.scad>
part = "letters";   // "base" | "letters"
BW = 34; BH = 11;
base_t = 0.8; letter_t = 0.4;
$fn = 160;
module cap(w,h) hull() for (s=[-1,1]) translate([s*(w-h)/2,0]) circle(d=h);
module fio(w,h,lw) difference() { cap(w,h); cap(w-2*lw,h-2*lw); }
if (part=="base") linear_extrude(base_t) cap(BW,BH);
if (part=="letters") translate([0,0,base_t]) linear_extrude(letter_t) union() {
    fio(BW-1.2, BH-1.2, 0.7);
    logo(hc=3.1, lw=0.6, g=0.55, sp=0.9);
}
