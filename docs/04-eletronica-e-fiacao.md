# Eletrônica e fiação

![Fiação](../ilustracoes/fiacao.svg)

## Motores verticais

Vista de cima, nariz para cima:

```
   M3 horário          M1 anti-horário
        \      nariz      /
         \               /
         /               \
        /      cauda      \
   M2 anti-horário     M4 horário
```

Esta ordem é a do ArduPilot para `Q_FRAME_TYPE` = 1 (X). **Se trocar dois motores, o avião
capota na decolagem.** Se um motor girar ao contrário, inverta 2 dos 3 fios dele, ou use o BLHeli.

Cada hélice precisa ser do sentido do seu motor, com o lado escrito para cima.

## Saídas

| Saída | Função | Liga em |
|---|---|---|
| S1 | 33 (Motor 1) | ESC frente-direita |
| S2 | 34 (Motor 2) | ESC trás-esquerda |
| S3 | 35 (Motor 3) | ESC frente-esquerda |
| S4 | 36 (Motor 4) | ESC trás-direita |
| S5 | 70 (acelerador) | ESC de cruzeiro |
| S6 | 4 (aileron) | servo esquerdo |
| S7 | 4 (aileron) | servo direito |
| S8 | 19 (profundor) | servo do profundor |
| S9 | 21 (leme) | servo do leme |

As saídas funcionam em grupos: S1–S2, S3–S4, S5–S7 e S8–S10. Cada grupo usa um só protocolo.
Por isso S1–S4 usam DShot, e o ESC de cruzeiro, no grupo dos ailerons, usa **PWM comum**.
Não ponha DShot na S5: os servos S6 e S7 parariam de funcionar.

## Sinais

| Dispositivo | Onde |
|---|---|
| Receptor FS-iA6B | saída iBUS no RX1 (`SERIAL1_PROTOCOL` = 23) |
| GPS BN-880 | UART3; o TX de um vai no RX do outro |
| Bússola do BN-880 e pitot | mesmo barramento I2C (SDA/SCL) |
| Configuração no solo | USB ou Wi-Fi da placa |

O Wi-Fi alcança poucas dezenas de metros. Serve para configurar, não para acompanhar o voo.

## Potência

- Bateria na entrada da placa; todos os ESCs na saída da placa. Assim o sensor mede tudo.
- O pairado usa ~40 A. A placa aguenta 90 A contínuos e o ArduPilot limita o total a 75 A.
- Solde o capacitor (1000 µF, 35 V) junto à entrada da bateria.
- Os servos usam o BEC da placa, em 5 V. **Retire o fio +5 V do conector do ESC de cruzeiro.**

## Antes de ligar

- [ ] Hélices **fora**
- [ ] Sem curto entre + e − (multímetro)
- [ ] Polaridade do XT60 conferida
- [ ] Fio +5 V do ESC de cruzeiro isolado
- [ ] Primeira ligação com limitador de corrente ("smoke stopper")
