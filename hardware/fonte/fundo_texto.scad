use <logo.scad>
// texto do fundo (espelhado para ler por baixo), z de -1 a 0.8
F="Liberation Sans:style=Bold"; G="Liberation Sans";
module L(t,s,y,f=G) translate([0,y]) text(t,size=s,font=f,halign="center",valign="center");
translate([0,0,-1]) linear_extrude(1.8) mirror([1,0,0]) {
  translate([0,31]) logo(hc=6.5, lw=0.9, g=1.0, sp=1.6);
  L("JOYSTICK  R-470",5,6,F);
  L("JL Martins & Luiz Pacheco",3.6,-7);
  L("base: maciek717 / CYUL",3.6,-19);
  L("CC BY-NC-SA  -  v1.4",3.6,-27);
}
