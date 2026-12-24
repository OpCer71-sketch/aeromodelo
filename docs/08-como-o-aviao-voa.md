# Como o avião se controla

![Curva coordenada](../ilustracoes/curva-coordenada.svg)

## No pairado

Os quatro motores verticais controlam tudo variando a rotação. Para inclinar, um lado
acelera e o outro reduz. Para girar o nariz, a placa acelera o par que gira em um sentido
e reduz o outro. Essa força de giro é fraca. Por isso os motores ficam inclinados 3° para fora, o que a reforça, e a placa
mantém o nariz virado para o vento.

## Em cruzeiro

Os motores verticais param e as superfícies assumem:

| Superfície | Servo | Efeito |
|---|---|---|
| Ailerons | S6, S7 | inclinam as asas; é a inclinação que faz a curva |
| Profundor | S8 | levanta ou baixa o nariz |
| Leme | S9 | coordena a curva |

Ao inclinar, parte da sustentação aponta para o lado e puxa o avião para dentro da curva.
Sobra menos força para cima, e o profundor compensa.

## Na transição

É o momento mais delicado. O motor do nariz acelera enquanto os verticais ainda seguram o peso. Acima de
12 m/s (`AIRSPEED_MIN`), eles reduzem aos poucos, em 5 s, até a asa sustentar sozinha.

## O que o ArduPilot faz

- **Navegação (L1):** decide quanto inclinar para seguir a rota.
- **Atitude:** move servos e motores para cumprir a inclinação pedida.
- **Energia (TECS):** combina profundor e motor para manter altura e velocidade.

Você define a missão; a placa cuida do resto. O piloto continua responsável e pode assumir a qualquer momento.
