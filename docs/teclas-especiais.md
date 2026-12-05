# Teclas especiais do Ringo (setas, FUNCTION, DELETE, GRAPHICS)

Essas teclas não fazem parte da matriz. Cada uma aciona uma chave analógica **MC14016**
(1C ou 1D) que simula a tecla da matriz e, por um OU de diodos (D1 a D7), liga também a
chave SHIFT (1D, controle no pino 6).

- DELETE, ← e → são ativas em nível baixo (pull-ups R8, R6, R7) e passam pela NOR **1B (MC14001)**.
- ↑, ↓, GRAPHICS e FUNCTION são ativas em nível alto (+5 V do pino 2 do J1/J2; pull-downs R5, R4, R3, R2).

| Tecla | Simula | Chave | Controle | Diodo |
|---|---|---|---|---|
| ← | SHIFT+5 | 1C | pino 13 | D3 |
| → | SHIFT+8 | 1D | pino 5 | D4 |
| ↑ | SHIFT+7 | 1C | pino 12 | D2 |
| ↓ | SHIFT+6 | 1C | pino 5 | D1 |
| FUNCTION | SHIFT+ENTER | 1D | pino 12 | D7 |
| DELETE | SHIFT+0 | 1C | pino 6 | D5 |
| GRAPHICS | SHIFT+9 | 1D | pino 13 | D6 |

Reposição: MC14016 → CD4066 (ou CD4016); MC14001 → CD4001. Use soquete.

O roteiro completo de diagnóstico está em [`pdf/checklist-teclas-especiais.pdf`](pdf/checklist-teclas-especiais.pdf).
