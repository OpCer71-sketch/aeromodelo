# Aeromodelo VTOL — QuadPlane 1,50 m

Asa fixa de foamboard com decolagem e pouso vertical, navegação por GPS (ArduPilot),
sem impressora 3D. Voa 15 km em cerca de 20 minutos, em circuito ao redor do piloto.

![Avião em voo, imagem de IA](ilustracoes/aviao-ia.jpg)

*Imagem gerada por IA a partir das medidas do projeto: o avião ainda não foi construído. Para construir, use as plantas:*

![Vista superior](ilustracoes/vista-superior.svg)

> **Calculado e testado no simulador, ainda não construído nem voado.** Siga os testes de
> [`docs/07`](docs/07-testes-e-seguranca.md) na ordem: são eles que validam os números.

## Por onde começar

| Arquivo | Conteúdo |
|---|---|
| [`AEROMODELO-VTOL.pdf`](AEROMODELO-VTOL.pdf) | Tudo em um documento, para ler ou imprimir |
| [`PROJETO.md`](PROJETO.md) | Conceito, números principais e regras de voo no Brasil |
| [`docs/01`](docs/01-lista-de-compras.md) | Lista de compras, onde comprar e em que ordem |
| [`docs/02`](docs/02-planta-e-medidas.md) | Planta e medidas |
| [`docs/03`](docs/03-construcao-passo-a-passo.md) | Construção |
| [`docs/04`](docs/04-eletronica-e-fiacao.md) | Eletrônica e fiação |
| [`docs/05`](docs/05-ardupilot-configuracao.md) | Configuração do ArduPilot |
| [`docs/06`](docs/06-missao-autonoma.md) | Missão, checklist e emergências |
| [`docs/07`](docs/07-testes-e-seguranca.md) | Testes em etapas e segurança |
| [`docs/08`](docs/08-como-o-aviao-voa.md) | Como o avião voa |
| [`docs/09`](docs/09-simulacao-e-incertezas.md) | Resultados do simulador e o que falta medir |
| [`ardupilot/quadplane.param`](ardupilot/quadplane.param) | Parâmetros iniciais, para carregar no Mission Planner |
| [`ilustracoes/`](ilustracoes) | Plantas SVG com cotas |

## Ferramentas

```
python3 ferramentas/calculos.py                  # peso, CG, estabilidade, energia
python3 ferramentas/desenhos.py                  # refaz as plantas
python3 ferramentas/gerar_missao.py -- LAT LON   # missão para o seu campo
python3 ferramentas/gerar_manual.py              # refaz o HTML e o PDF
python ferramentas/simular.py ./arduplane        # voa a missão no simulador (preparo no início do arquivo)
```

As medidas ficam no início de `ferramentas/calculos.py`. Se mudar alguma, rode os
scripts e atualize também o texto em `docs/`, que não é gerado automaticamente.
Edite sempre os arquivos `.md`; o HTML e o PDF são sobrescritos.

## Projeto irmão

O [minidrone com ESP32](https://github.com/OpCer71-sketch/drone) é um projeto pequeno e barato, controlado pelo celular, para
aprender solda, impressão 3D e pilotagem antes do avião. No computador, ele fica na subpasta `drone/`, com repositório próprio.
