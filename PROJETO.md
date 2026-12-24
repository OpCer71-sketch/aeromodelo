# Visão geral

Avião de asa alta com 4 motores verticais e 1 motor de tração no nariz. Os verticais
decolam e pousam; em cruzeiro ficam parados e a asa sustenta o voo. Entre os VTOL, é o tipo mais
simples de montar: não tem mecanismo de inclinação nem peça impressa.

![Vista superior](ilustracoes/vista-superior.svg)

## Números principais

| Item | Valor |
|---|---|
| Envergadura × corda | 1500 × 220 mm (0,33 m²) |
| Peso de decolagem | ~2,1 kg (máximo 2,3 kg) |
| CG | 66 mm atrás do bordo de ataque (30%); nunca além de 73 mm |
| Margem estática | ~13% |
| Estol / cruzeiro | ~10,2 / 14 m/s (37 / 50 km/h) |
| Pairado | ~590 W, 40 A |
| Cruzeiro | ~86 W, 6 A |
| Empuxo/peso na vertical | 2,6 com motores 2306 de 2400 KV |
| Bateria | LiPo 4S 5000 mAh ≥30C (74 Wh, ~500 g) |

Calculados por `ferramentas/calculos.py` e testados no simulador (`docs/09`). São estimativas até o avião voar.

## Os 15 km

| Vento | Tempo | Energia | Uso da bateria |
|---|---|---|---|
| 0 m/s | 20 min | 45 Wh | 61% |
| 3 m/s | 21 min | 46 Wh | 63% |
| **5 m/s (limite)** | **22 min** | **48 Wh** | **65%** |
| 8 m/s | 26 min | 55 Wh | 74% |

O tempo inclui 2 minutos de pairado e transições. Esses minutos gastam 40% da energia:
subir e descer sem demora economiza mais do que voar devagar.

## Regras de voo no Brasil

Conferido nos textos oficiais em 24/12/2026. Confirme antes de voar, porque as regras mudaram neste ano.

**ANAC — [Resolução 806/2026](https://pergamum.anac.gov.br/pergamum/vinculos/RA2026-0806.pdf)** (aeromodelos: uso só recreativo)

- Acima de 250 g, **cadastre no [SISANT](https://www.gov.br/anac/pt-br/assuntos/regulados/aviacao-geral/drones/novo-sisant)** e escreva o número no avião. Vale 24 meses.
- Fique a **30 m ou mais** de quem não participa do voo, sempre com o avião à vista.
- O piloto precisa poder intervir em qualquer fase do voo e ficar no comando o tempo todo.
- **Não exige seguro nem prova teórica.** Essas exigências são do [RBAC 100](https://pergamum.anac.gov.br/pergamum/vinculos/RBAC100EMD00.pdf),
  que não se aplica a aeromodelo recreativo à vista, até 120 m. Usar o avião para trabalho muda tudo.
- Menor de 18 anos voa acompanhado de piloto adulto.

**DECEA — [ICA 100-40](https://www.gov.br/defesa/pt-br/assuntos/aerolevantamento/arquivos/2026/ica-100-40-publicada-port-2094-dnor8-18-03-2026-bca-058-30-03-2026.pdf)** (em vigor desde 01/07/2026)

- Voo recreativo até **60 m de altura** e **300 m de distância horizontal**. É mais restrito que a ANAC, e é o que vale.
- Peça acesso pelo SARPAS, exceto em espaço aéreo destinado à recreação.
- Aeronave autônoma, que não permite intervenção do piloto, é proibida. Este projeto segue uma rota sozinho,
  mas o piloto assume a qualquer momento pelo rádio. A página de aeromodelismo da ANAC ainda diz que
  "é vedada a operação autônoma"; por isso, nunca voe sem o rádio na mão.

**Anatel:** rádio, receptor e módulos sem fio precisam de homologação.

Voar 7,5 km em linha reta é voo além da linha de visada: exige categoria específica, outro rádio e outro
nível de projeto. Está fora do escopo.
