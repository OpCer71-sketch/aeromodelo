# Testes e segurança

Faça na ordem. Só avance quando cumprir o critério. Depois de cada voo, baixe o log.

| Fase | Teste | Só avance se |
|---|---|---|
| 0 | Bancada, **sem hélices** | Ordem e giro dos motores, comandos, failsafe e corte corretos |
| 1 | Pulos de 30 cm em QSTABILIZE | 5 pulos nivelados, sem tendência a capotar |
| 2 | Pairado livre a 2–5 m | 3 voos de 1 min em QHOVER e QLOITER, motores mornos |
| 3 | Transição de ida a 40 m, em FBWA | Acelera e voa sem perder mais de 5 m |
| 4 | Voo de asa e volta ao pairado | 5 transições em cada sentido, sem susto |
| 5 | Missão de 1 volta | 2 execuções limpas, com cerca ativa |
| 6 | Mais voltas: 3, 6 e 12 | Pousa com 25% ou mais de bateria |

## Fase 1 — Primeiros pulos

- Vento abaixo de 3 m/s, grama curta, todos a 10 m ou mais.
- **Não segure o avião na mão nem o amarre a uma corda curta.** A corda confunde o controle e pode virar o avião.
- Suba o acelerador devagar. Se inclinar para um lado ainda no chão, **corte**: a causa costuma ser motor ou hélice trocados.

## Fase 2 — Pairado

- Compare a corrente com o previsto (~40 A). Acima de 48 A, revise peso e hélices.
- Se os quatro motores trabalham desiguais no log (`RCOU`), há CG fora do lugar ou motor torto.
- Diferença entre os pares M1+M2 e M3+M4 indica inclinação desigual dos motores.
- Rode o QAUTOTUNE em dia sem vento e guarde os ganhos.

## Fases 3 e 4 — Transição

- Faça a **40 m**: altura dá tempo de reagir e respeita o limite de 60 m.
- Transição sempre contra o vento.
- Se algo sair errado, volte para QLOITER.
- Em cruzeiro, anote a corrente real e corrija `calculos.py`.
- Compare o pitot com o GPS. Se bater, use `ARSPD_USE` = 1 e `Q_ASSIST_SPEED` = 11.

## Fase 6 — 15 km

Antes das 12 voltas, use o consumo de 6 voltas para prever o total. Não tente se a conta passar de 70% da bateria.

## Problemas comuns

| Sintoma | Causa provável | Ação |
|---|---|---|
| Capota na decolagem | Motor ou hélice trocados | Refazer a fase 0 |
| Oscilação rápida | Ganho alto ou barra solta | Conferir parafusos; reduzir `Q_A_RAT_*_P` e `_I` |
| Balanço lento | Ganho baixo ou CG errado | Conferir CG; refazer QAUTOTUNE |
| Gira sozinho ou guinada fraca | Inclinação dos motores errada ou desigual | Conferir os 3° para fora em cada base |
| Afunda na transição | Pouca velocidade ou bateria fraca | Conferir pitot, motor de cruzeiro e tensão |
| Nariz sobe e desce em cruzeiro | CG atrás | Mover a bateria para a frente |
| Erro de bússola com motor ligado | Fio de potência perto do GPS | Afastar; MAGFit |

## Segurança

- Hélice de 6" corta fundo. Conecte a bateria por último e desconecte primeiro.
- Óculos de proteção nas fases 1 e 2.
- Nunca se aproxime do avião armado.
- Carregue a LiPo com balanceador, em local não inflamável e com alguém por perto. Guarde a 3,8 V por célula. Descarte se estufar.
- Leve extintor ou balde de areia.
- Sem pessoas embaixo da área de voo.
