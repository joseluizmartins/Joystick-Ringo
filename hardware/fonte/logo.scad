// Logotipo RetroLABS: "Retro" + "LABS" sempre dentro de um fio retangular (cantos vivos)
// hc = altura das maiúsculas (mm); lw = espessura do fio; g = folga letras-fio
FONT = "Liberation Sans:style=Bold";
function wR(hc) = hc*2.611/0.698;     // largura de "Retro" (proporção da fonte)
function wL(hc) = hc*2.722/0.708;     // largura de "LABS"
function boxH(hc,lw,g) = hc + 2*(g+lw);
function boxW(hc,lw,g) = wL(hc) + 2*(1.4*g+lw);
function logoW(hc,lw,g,sp) = wR(hc) + sp + boxW(hc,lw,g);
module cap2(w,h) hull() for (s=[-1,1]) translate([s*(w-h)/2,0]) circle(d=h,$fn=128);
module word(t,w,hc) resize([w,hc]) offset(r=0.1,$fn=24) offset(delta=-0.1)
    text(t,size=10,font=FONT,halign="center",valign="center",$fn=48);
module logo(hc=3.2, lw=0.6, g=0.6, sp=0.9) {
    W = logoW(hc,lw,g,sp); bw = boxW(hc,lw,g); bh = boxH(hc,lw,g);
    translate([-W/2 + wR(hc)/2, 0]) word("Retro", wR(hc), hc);
    translate([W/2 - bw/2, 0]) {
        word("LABS", wL(hc), hc);
        difference() { square([bw,bh],center=true); square([bw-2*lw, bh-2*lw],center=true); }
    }
}
