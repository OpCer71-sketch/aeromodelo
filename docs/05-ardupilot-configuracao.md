# Configuração do ArduPilot

Para **ArduPlane 4.7**. Em versões anteriores vários parâmetros têm outro nome ou unidade; atualize a placa.

## Instalação

1. Tire as hélices.
2. No Mission Planner, instale o ArduPlane com o alvo **SpeedyBeeF405WING** (vale também para a Mini).
3. Carregue `ardupilot/quadplane.param`, reinicie e **carregue de novo**. Os parâmetros `Q_*` só
   aparecem depois de `Q_ENABLE` = 1.
4. Compare com o arquivo e confirme que nenhum foi recusado.

## Calibrações

| O quê | Como |
|---|---|
| Acelerômetro | 6 posições. No nível, deixe as **barras dos motores** na horizontal |
| Bússola | ao ar livre, longe de metal; depois do primeiro pairado, refine com o MAGFit a partir do log |
| Rádio | todos os canais, ordem AETR |
| Tensão e corrente | compare com multímetro e com o carregador |
| Pitot | cubra o tubo ao ligar; soprando, a leitura deve subir |
| ESC de cruzeiro | calibração normal de curso |

Com `PTCH_TRIM_DEG` = 4, o avião cruza com o nariz 4° acima da posição de pairado, porque a asa reta precisa
desse ângulo para sustentar. Ajuste depois dos primeiros voos.

## Failsafe do rádio

O FlySky não avisa a placa quando perde o sinal. Configure assim:

1. No FS-i6X, ajuste o failsafe do canal 3 para um valor abaixo do mínimo normal (menos de 950 µs).
2. Confirme que o acelerador no mínimo, em uso normal, fica **acima** de 980 µs.
3. Desligue o rádio: o Mission Planner deve mostrar failsafe, e após 5 s o modo deve mudar.

Não use a opção "manter última posição" (HOLD): a placa não perceberia a perda.

## Parâmetros importantes

| Parâmetro | Valor | Motivo |
|---|---|---|
| `Q_FRAME_TYPE` | 1 | X, com a ordem de motores de `docs/04` |
| `Q_M_PWM_TYPE` | 5 | DShot300 nos motores verticais |
| `Q_M_HOVER_LEARN` | 2 | aprende sozinho o acelerador de pairado |
| `Q_M_BAT_CURR_MAX` | 75 | limita a corrente total |
| `Q_ASSIST_SPEED` | 7 | abaixo disso, os motores verticais socorrem a asa; com o pitot validado, use 11 |
| `Q_ASSIST_ALT` | 25 | socorro também se o avião descer abaixo de 25 m em voo de asa |
| `Q_WVANE_ENABLE` | 1 | aponta o nariz para o vento no pairado |
| `Q_TRANS_DECEL` | 1,5 | começa a frear antes, para não passar do ponto de pouso |
| `AIRSPEED_MIN` / `CRUISE` | 12 / 14 | m/s; o estol é ~10,2 |
| `ARSPD_USE` | 0 | passe para 1 quando a leitura bater com o GPS em voltas sem vento |
| `Q_RTL_MODE` | 1 | volta voando e pousa na vertical |
| `FENCE_RADIUS` / `FENCE_ALT_MAX` | 280 / 58 | dentro dos limites recreativos |
| `BATT_FS_LOW_ACT` | 1 | bateria com 25%: volta para casa |
| `BATT_FS_CRT_ACT` | 4 | bateria com 15%: pousa onde estiver |

## Modos de voo

Chave de 3 posições no canal 5. Troque conforme a fase de teste (`docs/07`):

| Fase | Posição 1 (`FLTMODE1`) | Posição 2 (`FLTMODE4`) | Posição 3 (`FLTMODE6`) |
|---|---|---|---|
| 1 e 2 — pairado (padrão do arquivo) | QSTABILIZE (17) | QHOVER (18) | QLAND (20) |
| 3 e 4 — transições | QLOITER (19) | FBWA (5) | RTL (11) |
| 5 e 6 — missão | QLOITER (19) | RTL (11) | AUTO (10) |

O canal 7 arma e **corta todos os motores** (`RC7_OPTION` = 165). Use uma chave difícil de esbarrar: em voo, o corte derruba o avião.

## Em bancada, sem hélices

1. **Motor Test:** o Mission Planner gira em ordem horária, começando pela frente-direita. A → M1, B → M4, C → M2, D → M3.
2. Confira o sentido de giro de cada um.
3. Em FBWA, incline o avião para a direita: o aileron direito deve **descer** e o esquerdo, subir.
4. Baixe o nariz: o profundor deve **subir**.
5. Teste o failsafe e o corte dos motores.

## Referências

- [Montagem de QuadPlane](https://ardupilot.org/plane/docs/quadplane-frame-setup.html)
- [Dicas: X ou H, alinhamento, bateria](https://ardupilot.org/plane/docs/quadplane-tips.html)
- [Placa SpeedyBee F405 WING / Mini](https://ardupilot.org/plane/docs/common-speedybeef405wing.html)
- [Lista de parâmetros](https://ardupilot.org/plane/docs/parameters.html)
