# Planta e medidas

Medidas em mm. **BA** é o bordo de ataque (frente da asa); **BF**, o bordo de fuga.

## Asa

![Perfil KFm-2](../ilustracoes/perfil-kfm2.svg)

| Parâmetro | Valor |
|---|---|
| Envergadura × corda | 1500 × 220, reta (sem diedro) |
| Placa base | 2 × (750 × 220), 5 mm |
| Parte grossa | 2 camadas de 5 mm, do BA até 110 mm (50% da corda) |
| Tiras da parte grossa, por meia-asa | 2 de 750 × 72 e 2 de 750 × 28 |
| Longarina | tubo Ø10×8, centro a 77 mm do BA, no vão entre as tiras |
| Aileron | 400 × 45, de 320 a 720 mm do centro |
| Servo do aileron | a 500 mm do centro |

## Fuselagem

![Fuselagem](../ilustracoes/fuselagem.svg)

| Parâmetro | Valor |
|---|---|
| Seção | 90 × 90 por fora |
| Comprimento | 960; atrás da asa afina para 50 de altura |
| Firewall | 90 × 90, compensado 6 mm (2 × 3) |
| BA da asa | 200 mm atrás do firewall |
| Tampa do nariz | 165 × 90, com ímãs |
| Bateria | centro a ~165 mm do firewall (ajuste pelo CG) |
| Trem de pouso | altura 110, bitola 300 |

## Cauda

| Parâmetro | Valor |
|---|---|
| Estabilizador | 500 × 140, rente ao fim da fuselagem |
| Profundor | 56 mm de corda |
| Deriva | 200 de altura × 140 |
| Leme | 56 mm de corda |
| Braço de cauda | 589 mm (CG até 25% do estabilizador) |

## Barras e motores verticais

| Parâmetro | Valor |
|---|---|
| Barra | tubo quadrado de alumínio 12,7 × 12,7 × 1, com 540 mm |
| Posição | ±280 mm do centro, sobre a asa |
| Motor dianteiro | 174 mm à frente do BA |
| Motor traseiro | 86 mm atrás do BF |
| Entre motores | 480 mm no comprimento, 560 mm na largura |
| Fixação à asa | 3 parafusos M3×40 por barra: a 62, 92 e 160 mm do BA |
| Base do motor | compensado 40 × 40 × 6, com 2 parafusos M3 atravessando o tubo |
| Inclinação dos motores | **3° para fora**: calço de 2 mm sob a borda da base voltada para a fuselagem |

Os motores ficam a 240 mm do CG para os dois lados, e assim dividem o peso igualmente.
Os dois primeiros parafusos abraçam a longarina. **Não fure o tubo de carbono.**
A inclinação dos motores dá força para girar o nariz no pairado. Sem ela, o avião rodopiou no simulador.
Ela só vale com `Q_FRAME_TYPE` = 1; para dentro, teria o efeito contrário.
No parafuso traseiro, ponha um calço de 10 mm entre a barra e a parte fina da asa.

## Plano de corte

![Plano de corte](../ilustracoes/plano-de-corte.svg)

## Peso e CG

| Grupo | Peso |
|---|---|
| Asa, com longarina | 398 g |
| Fuselagem, cauda, reforços | 268 g |
| Barras, suportes, trem | 291 g |
| Motores, hélices e ESCs | 307 g |
| Placa, sensores, servos, fiação | 263 g |
| Cola, fita, tampa | 100 g |
| Bateria | 500 g |
| **Total** | **~2.130 g** |

O CG fica a **66 mm do BA** com a bateria instalada. Ajuste movendo a bateria, sem usar lastro.

## Comandos

| Comando | Curso |
|---|---|
| Ailerons | ±25° |
| Profundor | ±20° |
| Leme | ±25° |
