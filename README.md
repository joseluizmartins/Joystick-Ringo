# Joystick RetroLABS para o Ringo R-470

Joystick para o microcomputador brasileiro **Ringo R-470** (Ritas, 1983), ligado na porta **J6 (DIN de 10 pinos)**. O gabinete é um remix impresso em 3D do Competition Pro, com frisos no estilo do Ringo e o logotipo RetroLABS em baixo relevo.

**Projeto:** JL Martins / RetroLABS · Luiz Pacheco
**Versão atual:** v1.8
**Repositório:** https://github.com/joseluizmartins/Joystick-Ringo

![Joystick RetroLABS v1.8 montado, vista de frente](hardware/renders/render_v1.8_frente.png)

![Joystick RetroLABS v1.8 montado, vista de trás com os botões e a saída do cabo](hardware/renders/render_v1.8_traseira.png)

*Render da v1.8 montada. Casco e fundo vêm dos STLs deste repositório; alavanca, botões e cabo são representações genéricas. Script: `hardware/fonte/render_montagem_v18.scad`.*

![Logotipo RetroLABS em baixo relevo no topo do casco (v1.8)](hardware/renders/logo_baixo_relevo_topo.png)

*Topo do casco na v1.8, com o logotipo RetroLABS em baixo relevo.*

![Furo do cabo de 7 mm dividido entre casco e fundo](hardware/renders/corte_furo_cabo_7mm.png)

*Corte da parede traseira: furo do cabo da v1.7 (esquerda) e da v1.8 (direita).*

## Como baixar

```
git clone https://github.com/joseluizmartins/Joystick-Ringo.git
```

Ou use **Code → Download ZIP** na página do repositório. Os arquivos para imprimir estão em `hardware/stl/` e a placa pronta em `hardware/3mf/`.

## Conteúdo

| Pasta | O que tem |
|---|---|
| `hardware/stl/` | Peças da versão atual, já na orientação de impressão |
| `hardware/3mf/` | Placa de impressão com as peças da versão atual |
| `hardware/fonte/` | Scripts (Python e OpenSCAD) que geram as modificações do remix |
| `hardware/renders/` | Imagens de referência |
| `hardware/legado/` | Badge separado (até a v1.6) e a primeira caixa própria (v2), que foi substituída pelo remix |
| `docs/` | Ligação no J6, montagem, teclas do Disco Laser e PDFs de bancada |
| `docs/fontes-pdf/` | Scripts que geram os PDFs de bancada |
| `brand/` | Logotipo RetroLABS em SVG |

## Peças para imprimir (v1.8)

| Arquivo | Peça | Observação |
|---|---|---|
| `C64_Joystick_Top_Ringo_print.stl` | Casco superior | Imprime de cabeça para baixo; logotipo virado para a mesa |
| `C64_Joystick_Bottom_RetroLABS_print.stl` | Fundo | Gravação RetroLABS e créditos na face de baixo |
| `C64_Joystick_Flange_41mm_print.stl` | Disco guarda-pó Ø41 mm | Cobre o furo e os escareados da alavanca |
| `C64_Joystick_Flange_print.stl` | Disco original Ø39 mm | Opcional |

**PLA:** 6 paredes, 6 camadas de topo e de base, 40% de preenchimento giroide no casco superior.

## Ligação no Ringo

A porta J6 **não tem comum de joystick**: cada direção é o cruzamento de uma linha L com uma coluna C da matriz do teclado. Não use terra comum.

| Joystick | Tecla | J6 | J1/J2 (teclado) |
|---|---|---|---|
| Esquerda | 5 | 5 e 6 | 7 e 9 |
| Cima | 3 | 5 e 8 | 7 e 13 |
| Baixo | 6 | 7 e 6 | 11 e 9 |
| Direita | 8 | 7 e 8 | 11 e 13 |
| Fogo 1 | SHIFT | 10 e 9 | 19 e 16 |
| Fogo 2 | 0 | 7 e 9 | 11 e 16 |

Detalhes, cores do cabo e mapeamento do soquete DIN: [`docs/ligacao-J6.md`](docs/ligacao-J6.md) e [`docs/pdf/ficha-bancada-joystick-J6-DIN10.pdf`](docs/pdf/ficha-bancada-joystick-J6-DIN10.pdf).

## Documentação

- [Ligação no J6 e mapa de teclas](docs/ligacao-J6.md)
- [Montagem e lista de ferragens](docs/montagem.md)
- [Teclas do Disco Laser](docs/disco-laser.md)
- [Teclas especiais do Ringo (setas, FUNCTION)](docs/teclas-especiais.md)

## Créditos e licença

Remix de **"Competition Pro C64 Joystick (Frog)"** de **maciek717** ([Thingiverse 3273180](https://www.thingiverse.com/thing:3273180)), na versão remixada por **CYUL** ("Competition Pro C64 Joystick with flange and strain relief").

O modelo original é licenciado em **Creative Commons BY-NC-SA**, e este projeto herda a mesma licença: cite os autores, uso **não comercial** e redistribuição sob a mesma licença. Veja [`LICENSE.md`](LICENSE.md).

O esquema elétrico da Ritas e as ROMs de cartucho citados na documentação **não estão incluídos** neste repositório.
