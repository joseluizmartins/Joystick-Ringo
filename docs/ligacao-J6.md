# Ligação do joystick no J6 do Ringo R-470

Referência: esquema Ritas 101-C-0011, folha 2/6 (não incluído neste repositório).

## Por que não existe terra comum

O J6 não tem um "comum" de joystick. Cada direção é o cruzamento de uma **linha L** com uma
**coluna C** da matriz do teclado, igual a uma tecla. A ROM varre o teclado aterrando uma linha
de cada vez e lendo as colunas. Por isso **cada microswitch liga um fio de linha L a um fio de
coluna C**, sem GND. Se o chicote da alavanca vier com um fio comum ligando todos os COM,
retire-o.

## Pinagem do J6

| Pino | Sinal | Uso |
|---|---|---|
| 1 | GND | sem fio |
| 2 | Modem in | sem fio |
| 3 | +12 V | **sem fio — perigo** |
| 4 | Modem out | sem fio |
| 5 | L-1 (teclas 1 a 5) | Esquerda, Cima |
| 6 | C-5 | Esquerda, Baixo |
| 7 | L-5 (teclas 6 a 0) | Baixo, Direita, Fogo 2 |
| 8 | C-3 | Cima, Direita |
| 9 | C-1 | Fogo 1, Fogo 2 |
| 10 | L-4 (SHIFT a V) | Fogo 1 |

## Mapa final das teclas

| Joystick | Tecla | Linha | Coluna | J1/J2 (teclado) | J6 | `CODE INKEY$` |
|---|---|---|---|---|---|---|
| Esquerda | 5 | L-1 | C-5 | 7 e 9 | 5 e 6 | 33 |
| Cima | 3 | L-1 | C-3 | 7 e 13 | 5 e 8 | 31 |
| Baixo | 6 | L-5 | C-5 | 11 e 9 | 7 e 6 | 34 |
| Direita | 8 | L-5 | C-3 | 11 e 13 | 7 e 8 | 36 |
| Fogo 1 | SHIFT | L-4 | C-1 | 19 e 16 | 10 e 9 | 0 (com direita: 115) |
| Fogo 2 | 0 | L-5 | C-1 | 11 e 16 | 7 e 9 | 28 |

"Cima" é a tecla 3 porque a 7 (padrão do ZX81) fica na coluna C-4, que não sai no J6.

## Cabo manga (6 vias) e chicote da alavanca

COM de cada microswitch no fio de linha L; NA (com o fio colorido do chicote) no fio de coluna C.

| Cabo manga | Sinal | J1/J2 | J6 | Recebe |
|---|---|---|---|---|
| vermelho | L-1 | 7 | 5 | COM de Esquerda e Cima |
| laranja | L-5 | 11 | 7 | COM de Baixo, Direita e Fogo 2 |
| marrom | L-4 | 19 | 10 | COM do Fogo 1 |
| azul | C-5 | 9 | 6 | Esquerda (chicote amarelo) e Baixo (chicote verde) |
| verde | C-3 | 13 | 8 | Cima (chicote vermelho) e Direita (chicote laranja) |
| amarelo | C-1 | 16 | 9 | Fogo 1 (chicote azul) e Fogo 2 (chicote marrom) |

## Soquete DIN 10 (mapeado na bancada a partir do J1/J2)

Plugue macho visto pelo lado da solda = soquete do Ringo visto de frente.

| Cabo manga | Sinal | Posição no DIN |
|---|---|---|
| laranja | L-5 | anel, topo à esquerda |
| azul | C-5 | anel, topo à direita |
| verde | C-3 | anel, esquerda em cima |
| vermelho | L-1 | anel, direita em cima |
| amarelo | C-1 | anel, esquerda embaixo |
| marrom | L-4 | anel, embaixo à esquerda |
| — | GND, +12 V, modem | 3 furos internos + anel direita embaixo (sem fio) |

A numeração física do DIN 10 varia entre fabricantes: confirme com o multímetro antes de soldar
(procedimento no PDF de bancada).

## Teste no Ringo (BASIC do ZX81)

```
5 SLOW
10 PRINT AT 0,0;CODE INKEY$;"   "
20 GOTO 10
```

Palavras-chave entram por tecla (PRINT = P, AT = FUNCTION+M, CODE = FUNCTION+C,
INKEY$ = FUNCTION+I, GOTO = G, SLOW = SHIFT+E).

Teclas fantasmas só aparecem com os dois fogos juntos + baixo (fantasma V) ou + direita
(fantasma X). Use a restritora da alavanca em 4 direções.
