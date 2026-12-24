# Lista de compras

Preços vistos em anúncios brasileiros em **dezembro de 2026**. Os marcados com * são estimativas, sem anúncio
conferido. Preço de anúncio muda toda semana: use como ordem de grandeza.

## Eletrônica de voo

| Item | Buscar por | Qtde | Preço |
|---|---|---|---|
| Controladora | `"SpeedyBee F405 WING Mini"` | 1 | R$ 370 |
| GPS + bússola | `"BN-880 GPS compass"` (a bússola é obrigatória) | 1 | R$ 130 |
| Rádio + receptor | `"FlySky FS-i6X FS-iA6B"` | 1 | R$ 500 |
| Pitot | `"MS4525DO airspeed sensor"`, com tubo (recomendado) | 1 | R$ 280 |
| Cartão microSD | 8–32 GB, para os logs | 1 | — |

Sem pitot, o ArduPilot estima a velocidade. No simulador o avião completou a missão mesmo assim,
mas voou cerca de 2 m/s mais rápido que o pedido. O pitot dá mais margem contra o estol.

## Motores, ESCs e hélices

| Item | Especificação | Qtde | Preço |
|---|---|---|---|
| Motor vertical | **2306, 2300–2400 KV**, ~30 g (ex.: Emax ECO II 2306 2400KV) | 4 | R$ 500 |
| Motor de cruzeiro | 2216 900 KV | 1 | R$ 170 |
| ESC vertical | **45 A** BLHeli_S 4S com DShot, individual | 4 | R$ 430 |
| ESC de cruzeiro | 40 A 4S | 1 | R$ 100 |
| Hélice vertical | 6×3,5 ou 6×4, metade de cada sentido + reservas | 8 | R$ 60* |
| Hélice de cruzeiro | 9×6E | 3 | R$ 60* |
| Servo | MG90S (engrenagem metálica) | 4 | R$ 100 |

**Atenção ao KV.** Motores de 1700–1950 KV são feitos para bateria 6S. Em 4S falta empuxo, e no simulador
o avião não segurou a descida. Dados medidos com bateria 4S:

| Motor e hélice | Empuxo máximo | Corrente | Empuxo/peso do avião |
|---|---|---|---|
| 2206 2000 KV + 6045 | 845 g | 21 A | 1,6 |
| **2306 2400 KV + 6×3,5** | **1460 g** | **37 A** | **2,7** |
| 2306 2400 KV + 6×4 | 1595 g | 41 A | 3,0 |

No pairado cada motor faz só ~575 g, com cerca de 10 A.
Fontes: [2306 2400 KV](https://www.miniquadtestbench.com/assets/components/motordata/motorinfo.php?uid=259),
[2206 2000 KV](https://oscarliang.com/fpvmodel-mc2206-2000kv-motors/).

Não use o A2212 1400 KV no cruzeiro: com hélice de 9" em 4S ele trabalha sobrecarregado.

## Energia

| Item | Especificação | Qtde | Preço |
|---|---|---|---|
| Bateria | LiPo 4S 5000 mAh, **30C ou mais**, até 520 g, XT60 | 1 | R$ 400 |
| Carregador | iMAX B6 80 W, com balanceador, + fonte | 1 | R$ 250 |
| Alarme de tensão | `"buzzer lipo 2-4S"` | 1 | R$ 20* |

**Alternativa:** pack 4S2P de células de alta descarga (ex.: Molicel P28A, 25 A), **sem BMS** que
corte a saída. Não use pack comum de 3.400–3.500 mAh por célula: aguenta 8–10 A por
célula e o pairado pede ~20 A.

## Estrutura

| Item | Especificação | Qtde | Preço |
|---|---|---|---|
| Foamboard 5 mm | 96 × 66 cm ou maior, até 600 g/m² | 3 | R$ 120* |
| Tubo de carbono | Ø10×8 mm: 1,5 m inteiro, ou 2 de 1 m para emendar | 1 | R$ 320 |
| Tubo quadrado de alumínio | 12,7 × 12,7 × 1 mm (½"), 540 mm | 2 | R$ 40* |
| Barra chata de alumínio | 15 × 2 mm, 460 mm (trem) | 2 | R$ 25* |
| Compensado 3 mm | 30 × 30 cm | 1 | R$ 30* |
| Vareta de madeira | Ø8 mm, 300 mm (patins) | 2 | R$ 10* |
| Comandos | kit de horns, clevis e vareta de aço 1,5 mm | 1 | R$ 55* |
| Parafusos | M3×8 cabeça chata, M3×20, **M3×40**, porcas autotravantes, arruelas largas; 2 M4×40 de náilon | kit | R$ 40* |
| Colas | quente, CA média, epóxi 5 min | — | R$ 80* |
| Fita filamentosa e fita de empacotamento | | — | R$ 30* |
| Velcro, cinta de bateria, ímãs 8×2 mm | | — | R$ 40* |

Emenda do tubo: corte 2 × 750 mm e una com um bastão de carbono Ø8 mm de 200 mm, colado com epóxi.

## Elétrica

| Item | Preço |
|---|---|
| Fio silicone 14 AWG (bateria), 18 AWG (ESCs), 26 AWG (sinais) | R$ 35* |
| Conectores XT60 e de servo; capacitor 1000 µF 35 V | R$ 35* |
| Termorretrátil e espuma dupla face | R$ 25* |

## Totais

| Cenário | Total |
|---|---|
| Completo | **~R$ 4.255** |
| Sem o pitot | ~R$ 3.975 |
| Já tendo rádio e carregador | ~R$ 3.505 |

Os totais não incluem frete nem imposto de importação, então podem subir com os itens que só aparecem fora
do Brasil (abaixo). O rádio pode ser usado.
Não economize na placa, no GPS, na bateria nem nos parafusos das barras.

## Onde comprar

Tudo pode ser comprado pela internet, mas nem tudo em loja brasileira. Situação dos itens mais difíceis em
**24/12/2026** (confira estoque, entrega ao Brasil e imposto antes de pagar):

| Item | Situação |
|---|---|
| Controladora F405 WING Mini | Mercado Livre: [um anúncio indisponível](https://www.mercadolivre.com.br/flight-controller-speedybee-f405-mini-for-fixed-wing/p/MLB2002817578) e [outro sem estoque claro](https://www.mercadolivre.com.br/speedybeemini-controlador-de-voo--f405-wing-fc-80a-c-gps/up/MLBU739962760). [Loja de fora](https://soarskyrc.com/products/speedybee-f405-wing-mini-fixed-wing-flight-controller): US$ 80 |
| Motores 2306 2400 KV | Só achados fora: [US$ 16](https://www.bhphotovideo.com/c/product/1818743-REG/emax_eco223062400_eco_ii_2306_brushless.html) a US$ 22 cada |
| ESC 45 A individual | [Mercado Livre](https://lista.mercadolivre.com.br/esc-45a): ~R$ 430 o kit com 4; muitos vêm da China |
| Hélices 6×3,5 | Só achadas [fora](https://www.flycamdrones.com/product/hqprop-6x3-5x3-6035-6-inch-3-blade-propellers-set-2x-cw-2x-ccw-poly-carbonate/): 3 pás, furo de 5 mm, os dois sentidos de giro |
| Pitot MS4525DO | [AliExpress](https://www.aliexpress.us/item/3256808536545810.html): ~US$ 49 |

- **No Brasil, pela internet:** rádio, GPS, bateria, carregador, servos e tubo de carbono. Prefira bateria de
  vendedor no Brasil: LiPo tem restrição no transporte aéreo.
- **Na sua cidade:** foamboard (papelaria ou loja de maquete, onde dá para pesar a placa e ela não chega
  amassada); alumínio, compensado, parafusos e colas (loja de ferragens).

### Ordem de compra

1. Controladora e motores: são os mais difíceis, e o resto depende deles.
2. ESCs, hélices, GPS e pitot.
3. Rádio, servos e materiais da estrutura.
4. Bateria por último, para não envelhecer parada.

**Não troque** os motores por 1700 ou 1950 KV só porque são mais fáceis de achar. Se usar outra controladora,
revise antes a fiação (`docs/04`) e os parâmetros (`docs/05`).
