# Scripts de geração do remix

Os STLs em `hardware/stl/` já estão prontos; estes scripts registram como cada modificação foi
feita sobre o modelo original (maciek717 / CYUL), para refazer ou ajustar.

Dependências: Python 3 com `trimesh`, `manifold3d`, `shapely`, `numpy`; OpenSCAD 2021+ para os `.scad`.

| Script | Versão | O que faz |
|---|---|---|
| `frisos_ringo.py` | v1.1 | Frisos horizontais no estilo do Ringo no casco superior |
| `logo.scad`, `fundo_texto.scad`, `gravar_fundo.py` | v1.1–v1.4 | Logotipo e créditos gravados no fundo |
| `badge.scad`, `encaixe_badge.py` | v1.1–v1.6 | Badge separado e seu encaixe (legado) |
| `reforco.py` | v1.4 | Tampo de 5 mm fora da zona da alavanca e torres para insertos M3 |
| `disco_41mm.scad` | v1.5 | Disco guarda-pó de Ø41 mm |
| `entalhe_7mm.py` | v1.8 | Fecha o entalhe original e abre o furo de 7 mm do cabo, metade em cada peça |
| `logo_baixo_relevo_v18.py` | v1.7/v1.8 | Fecha o encaixe do badge e grava o logotipo em baixo relevo (usa `logo_geom.pkl`) |
| `render_montagem_v18.scad` | v1.8 | Render da montagem atual, a partir dos STLs de `hardware/stl/` (abrir no OpenSCAD com F5) |

Os arquivos de entrada (malhas do original e intermediárias) não estão no repositório: baixe o
modelo original no Thingiverse (thing 3273180, remix do CYUL) e ajuste os caminhos nos scripts.
