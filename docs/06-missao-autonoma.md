# Missão

![Missão](../ilustracoes/missao-perfil.svg)

O avião decola na vertical, faz 12 voltas de 200 m de raio ao redor do piloto e pousa no mesmo ponto.
São 15,1 km sem sair de vista. A curva é suave: cerca de 6° de inclinação.

## Gerar o arquivo

Use a latitude e a longitude do ponto de decolagem:

```
python3 ferramentas/gerar_missao.py -o teste.waypoints --voltas 1 --raio 150 -- LAT LON
python3 ferramentas/gerar_missao.py -o 15km.waypoints -- LAT LON
```

| Item | Comando | Valor |
|---|---|---|
| 1 | NAV_VTOL_TAKEOFF | sobe a 30 m |
| 2 | DO_CHANGE_SPEED | 14 m/s |
| 3 | NAV_LOITER_TURNS | 12 voltas, raio 200 m, altura 45 m |
| 4 | NAV_VTOL_LAND | pousa na decolagem |

Abra no Mission Planner e confira no mapa antes de ir a campo. Esta missão já foi voada no simulador (`docs/09`).

## Escolha do local

- Círculo de 300 m de raio **todo livre para pouso de emergência**, sem pessoas, casas, estradas, fios nem árvores acima de 20 m.
- Clareira de 30 × 30 m para decolar e pousar.
- Espaço aéreo consultado e solicitado no SARPAS.

## Checklist de campo

**Local**
- [ ] Vento até 5 m/s, sem chuva
- [ ] Autorização do SARPAS e certidão do SISANT em mãos; número do cadastro no avião
- [ ] Observador ao lado do piloto

**Avião**
- [ ] CG a 66 mm do BA, com bateria
- [ ] Hélices apertadas e no sentido certo
- [ ] Barras, motores e parafusos da asa firmes
- [ ] Comandos no sentido certo em FBWA
- [ ] Tampa presa

**Eletrônica**
- [ ] Bateria a 16,6 V ou mais
- [ ] 12 satélites ou mais, HDOP abaixo de 1,5
- [ ] Failsafe do rádio testado hoje
- [ ] Teste de alcance do rádio feito hoje
- [ ] Cerca ativa; missão certa carregada

**Voo**
- [ ] Todos a mais de 10 m; anuncie "ARMADO"
- [ ] Paire 10 s em QLOITER antes de passar para AUTO

## Durante o voo

- Rádio na mão e olhos no avião. O observador cuida do tempo e do espaço aéreo.
- Volte (RTL) se passar de 25 min, se o vento aumentar ou se algo parecer estranho.
- O buzzer da bateria não será ouvido a 200 m. Quem protege é o failsafe da placa.

## Emergências

| Situação | O que fazer |
|---|---|
| Falha de um motor vertical no pairado | O avião vai cair. Afaste-se e corte os motores perto do chão. Por isso, paire pouco e baixo, longe de todos |
| Falha de um motor vertical em cruzeiro | Não volte ao pairado. Plane em FBWA e pouse de barriga, na grama |
| Falha do motor de cruzeiro | A placa liga os verticais e volta sozinha (98 s no simulador, com muito consumo). Se estiver perto do chão ou com pouca bateria, passe para QLAND |
| Avião oscilando no pairado | Desça com suavidade em QLAND |
| Perda de rádio | Após 5 s, a placa volta e pousa sozinha |
| Bateria a 25% / 15% | Volta sozinho / pousa onde estiver |
| GPS ruim | FBWA para voar e QHOVER para pousar |
| Aeronave tripulada próxima | Desça e pouse imediatamente (obrigatório) |
