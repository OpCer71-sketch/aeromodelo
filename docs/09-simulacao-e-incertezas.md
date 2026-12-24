# Simulação e incertezas

O avião foi voado no simulador oficial do ArduPilot (SITL), com o ArduPlane 4.7.3, o arquivo
`ardupilot/quadplane.param` e a missão de `docs/06`. A massa, a asa e os motores do modelo são os deste projeto.

## Resultados

Nos dez cenários o avião decolou, voou e pousou sozinho, sem passar de 50 m de altura nem de 231 m de distância.

| Cenário | Voo | Bateria usada | Pouso a | Toque |
|---|---|---|---|---|
| Missão de 15 km, vento 2 m/s | 19,7 min | 53% | 0,0 m | 0,5 m/s |
| **Missão de 15 km, vento 5 m/s com turbulência** | **21,0 min** | **52%** | **0,4 m** | **0,7 m/s** |
| 3 voltas, vento 8 m/s | 7,2 min | 25% | 0,4 m | 0,8 m/s |
| 3 voltas, sem pitot | 5,8 min | 28% | 0,1 m | 0,6 m/s |
| 3 voltas, campo a 1000 m de altitude | 6,2 min | 27% | 0,2 m | 0,6 m/s |
| 3 voltas, avião com 2,3 kg | 6,5 min | 29% | 0,2 m | 0,6 m/s |
| Rádio desligado em voo | voltou e pousou em 63 s | — | 0,3 m | 0,5 m/s |
| Bateria baixa em voo | voltou e pousou em 70 s | — | 2,7 m | 0,7 m/s |
| Bateria crítica em voo | pousou onde estava, em 57 s | — | **210 m** | 0,7 m/s |
| Motor do nariz parado em voo | voltou com os verticais em 98 s | — | 0,2 m | 0,7 m/s |

"Pouso a" é a distância até o ponto de decolagem. Na bateria crítica o avião desce no próprio círculo:
**o campo precisa estar livre em toda a volta**, não só no centro.

O cálculo de `PROJETO.md` prevê 65% da bateria com vento de 5 m/s; o simulador, 52%. Planeje pelo valor maior.

## O que o simulador corrigiu

| Problema encontrado | Correção |
|---|---|
| Motores de 1950 KV não seguravam o avião na descida | Motores de 2300–2400 KV, próprios para 4S |
| O avião rodopiava no pairado, sem força de guinada | Motores inclinados 3° para fora; nariz para o vento (`Q_WVANE_ENABLE`) |
| Com vento, estol sem socorro dos motores verticais | `Q_ASSIST_SPEED` e `Q_ASSIST_ALT` ligados |
| Passava do ponto de pouso | Freada mais cedo (`Q_TRANS_DECEL` = 1,5) |

## Limites do simulador

O modelo é simplificado. Ele **não** testa:

- a fiação e a ordem real das saídas: o SITL usa pinagem própria, então a fase 0 de `docs/07` continua obrigatória;
- vibração, flexão da estrutura, interferência na bússola e aquecimento;
- o arrasto e o estol verdadeiros da asa, que entram como estimativa;
- os ganhos finos do controle no avião real, que dependem do QAUTOTUNE.

Os consumos também dependem das eficiências supostas no projeto, inclusive a do motor do nariz.

## O que já tem fonte e o que falta medir

| Item | Situação |
|---|---|
| Regras da ANAC e do DECEA | conferidas nos textos oficiais (`PROJETO.md`) |
| Empuxo e consumo dos motores verticais | ensaio medido em 4S (`docs/01`) |
| Parâmetros e missão | aceitos e voados no ArduPlane 4.7.3 |
| Peso do foamboard | 300 a 675 g/m² em [placas medidas](https://www.vortex-rc.com/2016/09/01/foamboard-comparion-review/); o projeto usa 500. **Pese a sua** |
| Preços | anúncios de dezembro de 2026; itens com * são estimativas |
| Peso final e CG | **pese e equilibre o avião pronto** |
| Consumo em cruzeiro | **meça nas fases 4 e 5** e corrija `calculos.py` |
| Resistência da estrutura | **só o avião real confirma**, por isso os testes em etapas |

## Repetir a simulação

O preparo está no início de `ferramentas/simular.py`. A bateria completa leva cerca de 15 minutos em um computador simples.
