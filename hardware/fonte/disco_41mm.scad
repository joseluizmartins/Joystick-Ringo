// Disco guarda-pó da alavanca — Ø41 mm (v1.5)
OD = 41;      // diâmetro externo
ID = 9.26;    // furo do eixo: igual ao disco original (que já serve no seu eixo)
T  = 1.15;    // espessura igual à original
CH = 0.35;    // chanfro na borda de cima
$fn = 180;
rotate_extrude() polygon([[ID/2,0],[OD/2,0],[OD/2,T-CH],[OD/2-CH,T],[ID/2,T]]);
