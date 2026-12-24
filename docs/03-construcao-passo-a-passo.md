# Construção passo a passo

**Ferramentas:** estilete novo, régua de metal de 1 m, esquadro, nível, furadeira com brocas de
3 e 4 mm, arco de serra, lixa, pistola de cola quente, balança de cozinha.

**Tempo:** cerca de 3 fins de semana.

Antes de cortar, pese uma placa de foamboard e divida pela área. O projeto usa 500 g/m²; as placas à venda
vão de 300 a 675. Até 600 g/m² o avião fica em ~2,25 kg e segue dentro do limite. Acima disso, troque de placa.

## 1. Asa

1. Corte as 2 placas base (750 × 220) em passadas leves de estilete.
2. Trace linhas a 72, 82 e 110 mm do BA.
3. Cole as tiras de 72 mm do BA até a primeira linha, em duas camadas.
4. Cole as tiras de 28 mm entre 82 e 110 mm, em duas camadas. Sobra um vão de 10 mm.
5. Una as meias-asas sobre uma mesa plana, com fita filamentosa por baixo.
6. Cole o tubo de carbono no vão com epóxi. Feche por cima com fita filamentosa.
7. Cole o reforço central de 300 × 220 por baixo, com as fibras do papel no sentido da envergadura.
8. Arredonde o BA com lixa e cubra com fita de empacotamento.
9. Recorte os ailerons (de 320 a 720 mm do centro, 45 mm de corda). Chanfre a dobra a 45° e
   ponha fita dos dois lados.

**Confira:** a asa apoiada na mesa não pode ter torção. Torção causa rolagem para um lado.

## 2. Barras dos motores verticais

É a etapa mais importante. Faça antes de fechar a fuselagem.

1. Corte os 2 tubos quadrados com 540 mm. Marque o centro: ele fica a **66 mm do BA**.
2. Marque os motores a 240 mm do centro, para cada lado.
3. Fure barra, asa e placa de compensado juntas, a 62, 92 e 160 mm do BA.
4. Ponha o calço de 10 mm sob a barra no furo de 160 mm.
5. Aperte com M3×40, arruela larga e porca autotravante, com o compensado por baixo da asa.
   Pare quando a espuma começar a ceder.
6. Fixe os motores nas bases de compensado com M3×8 de cabeça chata, **embutida** embaixo,
   para a base assentar no tubo. Confira que o parafuso não toca o enrolamento.
7. Ponha um calço de **2 mm sob a borda interna** de cada base (lado da fuselagem). Os quatro motores
   ficam inclinados 3° **para fora**, no sentido da ponta da asa.
8. Prenda cada base ao tubo com 2 parafusos M3×20 atravessados e trava-rosca.

**Confira:** com a asa nivelada, meça a distância da mesa às pontas de cada hélice.

- Hélice atravessada (de lado a lado): a ponta de dentro fica **8 mm mais alta** que a de fora, igual nos quatro motores.
- Hélice no sentido do voo: as duas pontas na mesma altura.
- Tolerância: 2 mm. Cada 3 mm de erro é cerca de 1°.

## 3. Fuselagem

1. Corte 2 laterais, fundo e topo (960 × 90). Afine as laterais de 90 para 50 mm entre 430 e 960 mm.
2. O fundo e o topo ficam entre as laterais: apare a largura para 80 mm.
3. Cole os 6 quadros internos: na bateria, nos dois arcos do trem, no BA e no BF da asa e a 650 mm.
   Recorte o centro deles para passar bateria e fios.
4. Cole o firewall com epóxi e cantoneiras. Dê 2° de inclinação para baixo ao motor.
5. Recorte a tampa do nariz (25 a 190 mm do firewall) e ponha os ímãs.
6. Reforce com compensado os dois pontos dos parafusos M4 da asa.
7. Instale a bandeja da bateria com velcro e cinta, com espaço para deslizar 30 mm.

## 4. Trem de pouso

1. Dobre as duas tiras de 15 × 2 × 460 em arco: 90 mm retos no centro, pernas abertas até 300 mm de
   bitola, com 110 mm de altura.
2. Parafuse sob os quadros a 146 e 386 mm do firewall, com compensado por dentro.
3. Una os pés de cada lado com vareta de Ø8 mm.

**Confira:** a hélice de 9" deve ficar a cerca de 40 mm do chão.

## 5. Cauda

1. Recorte profundor e leme (56 mm de corda) com dobradiça de fita dos dois lados.
2. Cole o estabilizador paralelo à asa e a deriva a 90° dele.
3. Meça da ponta da asa à ponta do estabilizador nos dois lados: deve dar igual.
4. Instale os servos a ~480 mm do firewall. Guie as varetas em tubos, a cada 15 cm, para não flambarem.

## 6. Eletrônica

1. Fixe os ESCs verticais sob a asa, ao lado das barras, expostos ao ar.
2. Ponha a placa no CG, sobre espuma, com a seta para a frente.
3. Monte o GPS no mastro de 80 mm atrás da asa, longe dos fios de potência.
4. Ponha o pitot em uma meia-asa, fora do sopro das hélices, com o tubo 40 mm à frente do BA.
5. Siga `docs/04` para a fiação.

## 7. Conferência final

- [ ] CG a 66 mm do BA, com bateria
- [ ] Peso até 2,3 kg
- [ ] Equilíbrio lateral: apoiado pelo eixo, não cai para um lado
- [ ] Parafusos das barras com porca autotravante
- [ ] Comandos sem folga
- [ ] Nada solto que alcance uma hélice
