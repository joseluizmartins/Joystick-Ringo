# Teclas lidas pelo Disco Laser (cartucho Ritas)

Análise feita no binário do cartucho (mapeado em `$2000`) para conferir a compatibilidade
com o joystick. O binário **não está incluído** neste repositório.

O jogo não lê a porta `$FE` diretamente: chama as rotinas KEYBOARD (`$02BB`) e DECODE
(`$07BD`) da ROM.

| Função | Onde no código | Tecla |
|---|---|---|
| Mover | `$2202`, compara com a tabela em `$272B` | 5 ou B / 8 ou M |
| Atirar | `$2557`, testa só o bit do SHIFT (`BIT 0,H`) | **SHIFT** (soltar entre tiros) |
| Iniciar | `$2D99`, compara o retorno do KEYBOARD com `$F6EF` | **SHIFT + 8** (seta → do Ringo) |

Com o joystick: esquerda (5) e direita (8) movem, **Fogo 1 (SHIFT)** atira e
**Fogo 1 + direita** inicia a partida. O espaço não é usado para atirar.
