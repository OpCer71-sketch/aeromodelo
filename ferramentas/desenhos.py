#!/usr/bin/env python3
"""Gera as plantas em ilustracoes/ a partir das medidas de calculos.py."""
from pathlib import Path
import calculos as c

OUT = Path(__file__).resolve().parent.parent / "ilustracoes"
ASA, FUS, MOT, AVI, CGc, COT = "#a80", "#446", "#36c", "#080", "#c00", "#08c"


class Svg:
    def __init__(s, w, h, titulo, sub):
        s.b = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif">',
               f'<title>{titulo}</title>',
               '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
               '<path d="M0,0 L8,4 L0,8 Z" fill="#36c"/></marker></defs>',
               f'<rect width="{w}" height="{h}" fill="#fdfdfa"/>']
        s.t(w/2, 30, titulo, 20, "#222", "middle", True)
        s.t(w/2, 50, sub, 12, "#666", "middle")

    def raw(s, x): s.b.append(x)

    def t(s, x, y, txt, size=11, cor="#333", anc="start", bold=False):
        s.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{cor}" text-anchor="{anc}"'
                   f'{" font-weight=\"bold\"" if bold else ""}>{txt}</text>')

    def r(s, x, y, w, h, fill="none", cor="#333", lw=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{cor}" stroke-width="{lw}"{d}/>')

    def l(s, x1, y1, x2, y2, cor="#333", lw=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{cor}" stroke-width="{lw}"{d}/>')

    def circ(s, x, y, r, fill="none", cor="#333", lw=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{cor}" stroke-width="{lw}"{d}/>')

    def path(s, d, fill="none", cor="#333", lw=1.5, extra=""):
        s.b.append(f'<path d="{d}" fill="{fill}" stroke="{cor}" stroke-width="{lw}" {extra}/>')

    def ch(s, x1, x2, y, txt):          # cota horizontal
        s.l(x1, y, x2, y, COT, 1); s.l(x1, y-5, x1, y+5, COT, 1); s.l(x2, y-5, x2, y+5, COT, 1)
        s.t((x1+x2)/2, y-5, txt, 11, COT, "middle")

    def cv(s, y1, y2, x, txt, lado="end"):   # cota vertical
        s.l(x, y1, x, y2, COT, 1); s.l(x-5, y1, x+5, y1, COT, 1); s.l(x-5, y2, x+5, y2, COT, 1)
        s.t(x + (-8 if lado == "end" else 8), (y1+y2)/2+4, txt, 11, COT, lado)

    def notas(s, x, y, w, linhas, titulo="Notas"):
        s.r(x, y, w, 26+18*len(linhas), "#f6f6f2", "#ccc", 1)
        s.t(x+14, y+19, titulo, 12, "#222", bold=True)
        for i, n in enumerate(linhas): s.t(x+14, y+38+18*i, n, 11)

    def salva(s, nome):
        (OUT/nome).write_text("\n".join(s.b + ["</svg>\n"]), encoding="utf-8")


def vista_superior():
    s = Svg(1000, 860, "Vista superior — QuadPlane 1,50 m", "escala 1 mm = 0,55 px · nariz para cima · medidas em mm")
    k = .55; X = lambda y: 500 + y*k; Y = lambda x: 130 + x*k
    s.l(X(-114), Y(-30), X(114), Y(-30), CGc, 3)
    s.t(X(125), Y(-26), "hélice 9×6 (tração)", 11, CGc)
    h = c.FUS_LADO/2
    s.path(f"M{X(-h)},{Y(0)} L{X(h)},{Y(0)} L{X(h)},{Y(430)} L{X(25)},{Y(c.FUS_COMP)} L{X(-25)},{Y(c.FUS_COMP)} L{X(-h)},{Y(430)} Z", "#eef", FUS, 2)
    # empenagem
    s.r(X(-c.EST_ENV/2), Y(c.EST_X), c.EST_ENV*k, c.EST_CORDA*k, "#fff8e0", ASA, 2)
    s.l(X(-c.EST_ENV/2), Y(c.FUS_COMP-56), X(c.EST_ENV/2), Y(c.FUS_COMP-56), ASA, 1.5, "4,2")
    s.r(X(-2.5), Y(c.FUS_COMP-c.DER_CORDA), 5*k, c.DER_CORDA*k, ASA, ASA, 1)
    s.t(X(-240), Y(c.EST_X+45), "estabilizador 500 × 140", 11, ASA)
    s.t(X(-240), Y(c.FUS_COMP-20), "profundor 56 (S8)", 10, ASA)
    s.t(X(12), Y(c.FUS_COMP-20), "deriva + leme (S9)", 10, ASA)
    # asa
    s.r(X(-750), Y(c.ASA_X), 1500*k, c.CORDA*k, "#fff8e0", ASA, 2)
    s.r(X(-750), Y(c.ASA_X), 1500*k, c.DEGRAU*k, "#fbe9b0", ASA, 1)
    s.t(X(-740), Y(c.ASA_X+45), "parte grossa (15 mm)", 10, ASA)
    s.t(X(-740), Y(c.ASA_X+150), "parte fina (5 mm)", 10, ASA)
    s.l(X(-750), Y(c.ASA_X+c.LONGARINA), X(750), Y(c.ASA_X+c.LONGARINA), "#777", 4, "10,4")
    s.t(X(420), Y(c.ASA_X+66), "tubo carbono Ø10 (a 77 do BA)", 10, "#555")
    for sg in (-1, 1):
        x0 = c.AILERON_INI if sg > 0 else -c.AILERON_INI-c.AILERON_ENV
        s.r(X(x0), Y(c.ASA_X+175), c.AILERON_ENV*k, 45*k, "#fff", ASA, 1.5, "4,2")
        s.t(X(x0+200), Y(c.ASA_X+203), f"aileron 400 × 45 ({'S7' if sg > 0 else 'S6'})", 10, ASA, "middle")
        s.r(X(sg*500-12), Y(c.ASA_X+128), 24*k, 24*k, "#cde", MOT, 1)
    # bateria
    _, xb = c.balanco()
    s.r(X(-23), Y(xb-70), 46*k, 140*k, "#efe", AVI, 1.5, "5,3")
    s.t(X(-52), Y(xb-52), "bateria LiPo", 10, AVI, "end")
    s.t(X(-52), Y(xb-32), f"(centro a ~{xb:.0f} do firewall)", 10, AVI, "end")
    # barras e motores
    f, t = c.CG_X-c.MOTOR_DX, c.CG_X+c.MOTOR_DX
    for sg in (-1, 1):
        x = sg*c.BARRA_Y
        s.r(X(x-6.35), Y(c.CG_X-c.BARRA_COMP/2), 12.7*k, c.BARRA_COMP*k, "#c9c9c9", "#555")
        for px in (62, 92, 160): s.circ(X(x), Y(c.ASA_X+px), 2.6, CGc, CGc, 1)
        for px in (f, t):
            s.circ(X(x), Y(px), c.HELICE_V/2*k, "none", MOT, 1.5, "6,4"); s.circ(X(x), Y(px), 6, MOT, MOT)
    # M1 FD anti-h, M2 TE anti-h, M3 FE horário, M4 TD horário
    for nome, sx, px, cw in (("M1", 1, f, 0), ("M2", -1, t, 0), ("M3", -1, f, 1), ("M4", 1, t, 1)):
        cx, cy, r = X(sx*c.BARRA_Y), Y(px), 25
        a = f"M{cx-r*.8},{cy-r*.6} A{r},{r} 0 0 1 {cx+r*.8},{cy-r*.6}" if cw else f"M{cx+r*.8},{cy-r*.6} A{r},{r} 0 0 0 {cx-r*.8},{cy-r*.6}"
        s.path(a, "none", MOT, 1.8, 'marker-end="url(#a)"')
        s.t(cx+sx*52, cy-2, nome, 14, MOT, "start" if sx > 0 else "end", True)
        s.t(cx+sx*52, cy+13, "horário" if cw else "anti-horário", 11, MOT, "start" if sx > 0 else "end")
    # CG
    cy = Y(c.CG_X)
    s.path(f"M500,{cy-8} L508,{cy} L500,{cy+8} L492,{cy} Z", CGc, CGc)
    s.t(X(55), cy+3, "CG: 66 do BA (30%)", 11, CGc, bold=True)
    # cotas
    s.ch(X(-c.BARRA_Y), X(c.BARRA_Y), 78, "560 entre barras")
    s.ch(X(-750), X(750), Y(610), ""); s.t(X(-420), Y(610)-5, "envergadura 1500", 11, COT)
    s.cv(Y(f), Y(c.ASA_X), X(-395), "174")
    s.cv(Y(c.ASA_X+220), Y(t), X(-395), "86")
    s.cv(Y(c.ASA_X), Y(c.ASA_X+220), X(-765), "220")
    s.cv(Y(f), Y(t), X(850), "480", "start")
    s.cv(Y(0), Y(c.FUS_COMP), X(335), "")
    s.t(X(345), Y(740), "fuselagem 960", 11, COT)
    s.notas(60, 720, 880, [
        "Os motores ficam a 240 mm do CG, para a frente e para trás: os quatro dividem o peso por igual no pairado.",
        "Motores inclinados 3° para FORA: calço de 2 mm sob a borda da base voltada para a fuselagem.",
        "Numeração e giro do ArduPilot com Q_FRAME_TYPE = 1 (X). O giro indicado é o visto de cima.",
        "Pontos vermelhos: parafusos M3 a 62, 92 e 160 mm do BA. Os dois primeiros abraçam o tubo; nunca fure o carbono.",
        "O aileron começa a 320 mm do centro, por fora da barra (280 mm), para não bater nela."])
    s.salva("vista-superior.svg")


def perfil():
    s = Svg(900, 470, "Perfil KFm-2 — seção da asa", "escala 1 mm = 2,6 px (altura ampliada 1,5×) · bordo de ataque à esquerda")
    k, kv = 2.6, 3.9; X = lambda x: 160 + x*k; y0 = 230
    s.r(X(0), y0, 220*k, 5*kv, "#fff8e0", ASA, 2)
    for i in (1, 2):
        s.r(X(0), y0-5*kv*i, 72*k, 5*kv, "#fbe9b0", ASA); s.r(X(82), y0-5*kv*i, 28*k, 5*kv, "#fbe9b0", ASA)
    s.path(f"M{X(0)},{y0-10*kv} Q{X(-9)},{y0-2*kv} {X(0)},{y0+5*kv}", "#fbe9b0", ASA, 2)
    s.raw(f'<ellipse cx="{X(77)}" cy="{y0-5*kv}" rx="{5*k}" ry="{5*kv}" fill="#bbb" stroke="#333" stroke-width="2"/>')
    s.raw(f'<ellipse cx="{X(77)}" cy="{y0-5*kv}" rx="{4*k}" ry="{4*kv}" fill="#fdfdfa" stroke="#333"/>')
    s.t(X(77), y0-10*kv-10, "tubo Ø10 no vão de 10 mm", 11, "#333", "middle")
    s.l(X(175), y0-6, X(175), y0+5*kv+6, MOT, 2); s.t(X(197), y0-8, "aileron 45", 11, MOT, "middle")
    s.path(f"M{X(112)},{y0-34} Q{X(135)},{y0-34} {X(128)},{y0-12} Q{X(118)},{y0-10} {X(116)},{y0-22}", "none", "#0a0", 1.5)
    s.t(X(133), y0-32, "degrau voltado para TRÁS", 11, "#0a0")
    s.path(f"M{X(66)},{y0+5*kv+22} l6,-12 l6,12 Z", CGc, CGc); s.t(X(66)+3, y0+5*kv+38, "CG 66 (30%)", 11, CGc, "middle", True)
    s.ch(X(0), X(110), 130, "110 — 2 camadas extras de 5 mm (até 50% da corda)")
    s.ch(X(0), X(77), 160, "77")
    s.ch(X(0), X(220), 330, "corda 220")
    s.t(X(-50), y0, "ar →", 13, "#0a0")
    s.notas(60, 355, 780, [
        "KFm-2: a parte grossa é a da FRENTE. Depois do degrau, a asa segue só com a placa base até o bordo de fuga.",
        "Não há canal para cortar: tiras de 72 e 28 mm deixam um vão de 10 mm, onde o tubo encaixa apoiado na placa base.",
        "Espessura: 15 mm na frente (6,8% da corda) e 5 mm atrás. Feche o vão por cima com fita filamentosa."])
    s.salva("perfil-kfm2.svg")


def fuselagem():
    s = Svg(1000, 670, "Fuselagem — vista lateral", "escala 1 mm = 0,8 px · nariz à esquerda · medidas em mm")
    k = .8; X = lambda x: 130 + x*k; top = 250; Y = lambda z: top + z*k   # z para baixo a partir do topo
    s.path(f"M{X(0)},{Y(0)} L{X(c.FUS_COMP)},{Y(0)} L{X(c.FUS_COMP)},{Y(c.FUS_CAUDA)} L{X(430)},{Y(90)} L{X(0)},{Y(90)} Z", "#eef", FUS, 2)
    s.r(X(-3), Y(0), 3, 90*k, "#d9a", "#747")
    s.r(X(-28), Y(30), 25*k, 30*k, MOT, MOT); s.l(X(-32), Y(45-114), X(-32), Y(45+114), CGc, 3)
    s.t(X(-40), Y(45-114)-8, "hélice 9\"", 11, CGc, "middle")
    s.t(X(6), Y(84), "firewall", 10, "#747")
    # tampa do nariz
    s.l(X(25), Y(0), X(190), Y(0), AVI, 5); s.t(X(28), Y(13), "tampa 165 × 90 (ímãs)", 10, AVI)
    _, xb = c.balanco()
    s.r(X(xb-70), Y(48), 140*k, 35*k, "#efe", AVI); s.t(X(xb), Y(70), "bateria LiPo 4S", 11, AVI, "middle")
    s.r(X(42), Y(20), 34*k, 14*k, "#fde", "#a3a"); s.t(X(80), Y(32), "ESC 40 A", 9, "#a3a")
    s.r(X(c.CG_X-19), Y(22), 38*k, 14*k, "#ffd", "#c60"); s.t(X(c.CG_X+24), Y(34), "FC", 10, "#c60")
    s.r(X(465), Y(28), 24*k, 24*k, "#cde", MOT); s.r(X(495), Y(28), 24*k, 24*k, "#cde", MOT)
    s.t(X(465), Y(66), "servos da cauda", 10, MOT); s.l(X(520), Y(35), X(895), Y(10), "#666", 1, "6,3")
    # asa
    s.r(X(c.ASA_X), Y(-5), 220*k, 5*k, "#fff8e0", ASA); s.r(X(c.ASA_X), Y(-15), 110*k, 10*k, "#fbe9b0", ASA)
    s.t(X(425), Y(14), "asa removível (2 × M4 náilon)", 10, ASA)
    # barra e motores
    s.r(X(c.CG_X-c.BARRA_COMP/2), Y(-27.7), c.BARRA_COMP*k, 12.7*k, "#c9c9c9", "#555", 1)
    for x in (c.CG_X-c.MOTOR_DX, c.CG_X+c.MOTOR_DX):
        s.r(X(x-14), Y(-52), 28*k, 18*k, MOT, MOT); s.l(X(x-76), Y(-57), X(x+76), Y(-57), MOT, 2.5)
    s.t(X(c.CG_X), Y(-34), "barra VTOL (tubo de alumínio 12,7 × 12,7 × 540)", 10, "#555", "middle")
    # GPS, cauda
    s.l(X(600), Y(0), X(600), Y(-80), "#888", 2); s.r(X(586), Y(-92), 28*k, 12*k, "#cde", MOT)
    s.t(X(600), Y(-99), "GPS + bússola (mastro 80)", 10, MOT, "middle")
    s.r(X(c.EST_X), Y(-5), 140*k, 5*k, "#fff8e0", ASA)
    s.r(X(c.EST_X), Y(-5-c.DER_ALT), 140*k, c.DER_ALT*k, "#fff8e0", ASA, 2)
    s.l(X(c.FUS_COMP-56), Y(-5-c.DER_ALT), X(c.FUS_COMP-56), Y(-5), ASA, 1.5, "4,2")
    s.t(X(c.EST_X+42), Y(-100), "deriva", 10, ASA, "middle"); s.t(X(c.FUS_COMP-28), Y(-100), "leme", 10, ASA, "middle")
    # trem
    for x in (146, 386):
        s.r(X(x-7), Y(90), 15*k, c.TREM_ALT*k, "#bbb", "#555", 1)
    s.r(X(120), Y(90+c.TREM_ALT)-4, 292*k, 8, "#ddd", "#555")
    chao = Y(90+c.TREM_ALT)+4
    s.l(60, chao, 960, chao, "#999", 1.5, "8,5"); s.t(955, chao+15, "solo", 10, "#777", "end")
    # CG
    s.l(X(c.CG_X), Y(-22), X(c.CG_X), Y(125), CGc, 1.5, "5,3"); s.t(X(c.CG_X)+5, Y(122), "CG", 12, CGc, bold=True)
    # cotas
    s.cv(Y(90), chao, X(560), "110 (trem)", "start")
    s.cv(Y(45+114), chao, X(-55), f"{90+110-159:.0f}")
    y = chao+40
    s.ch(X(0), X(c.ASA_X), y, "200"); s.ch(X(c.ASA_X), X(c.CG_X), y, "66"); s.ch(X(c.CG_X), X(c.EST_X+35), y, "braço de cauda 589")
    s.ch(X(0), X(c.FUS_COMP), y+32, "960")
    s.notas(130, y+52, 768, [
        "A hélice de 9\" desce 69 mm abaixo da fuselagem. Com trem de 110 mm sobram 41 mm até o chão; não use trem mais baixo.",
        "Bateria e ESC saem pela tampa do nariz. FC e fiação ficam sob a asa, que solta com dois parafusos.",
        "Trem: dois arcos de alumínio 15 × 2 mm (bitola 300 mm), ligados embaixo por varetas de madeira Ø8 mm."])
    s.salva("fuselagem.svg")


def plano_corte():
    """Peças em mm, posicionadas e verificadas contra placas de 960 × 660."""
    P = [
        ("PLACA 1 — asa esquerda e direita", [
            (0, 0, 750, 220, "placa base E 750×220"), (0, 225, 750, 220, "placa base D 750×220"),
            (0, 450, 750, 72, "asa frente 750×72"), (0, 527, 750, 72, "asa frente 750×72"),
            (0, 604, 750, 28, "750×28"), (760, 0, 140, 500, "estabilizador 140×500"),
            (760, 505, 140, 140, "trem/reparo")]),
        ("PLACA 2 — asa e fuselagem", [
            (0, 0, 750, 72, "asa frente 750×72"), (0, 77, 750, 72, "asa frente 750×72"),
            (0, 154, 750, 28, "750×28"), (0, 187, 750, 28, "750×28"), (0, 220, 750, 28, "750×28"),
            (0, 253, 960, 90, "lateral 960×90"), (0, 348, 960, 90, "lateral 960×90"),
            (0, 443, 960, 90, "fundo 960×90"), (0, 538, 960, 90, "topo 960×90 (tampa sai daqui)")]),
        ("PLACA 3 — cauda, reforços e reserva", [
            (0, 0, 200, 140, "deriva 200×140"), (205, 0, 80, 80, "quadro"), (290, 0, 80, 80, "quadro"),
            (375, 0, 80, 80, "quadro"), (460, 0, 80, 80, "quadro"), (545, 0, 80, 80, "quadro"),
            (630, 0, 80, 80, "quadro"), (0, 145, 300, 220, "reforço central 300×220"),
            (305, 145, 600, 60, "cantoneiras 10 × (600×6)"), (305, 210, 600, 155, "caixas de servo, bandeja"),
            (0, 370, 960, 290, "RESERVA — guarde para reparos")])]
    for nome, pecas in P:      # confere limites e sobreposição
        for i, (x, y, w, h, n) in enumerate(pecas):
            assert x+w <= 960 and y+h <= 660, (nome, n)
            for x2, y2, w2, h2, n2 in pecas[:i]:
                assert x >= x2+w2 or x2 >= x+w or y >= y2+h2 or y2 >= y+h, (nome, n, n2)
    k = .5
    s = Svg(1010, 960, "Plano de corte — foamboard 5 mm", "3 placas de 960 × 660 mm · escala 1 mm = 0,5 px · peças com 5 mm de folga")
    for i, (nome, pecas) in enumerate(P):
        ox, oy = (20 if i % 2 == 0 else 512), 95 + 385*(i//2)
        s.t(ox, oy-8, nome, 13, "#222", bold=True); s.r(ox, oy, 960*k, 660*k, "#fff", "#333", 2)
        for x, y, w, h, n in pecas:
            cor = "#fff8e0" if any(q in n for q in ("asa", "base", "750", "estab", "deriva")) else "#eef" if "960×90" in n else "#eee"
            s.r(ox+x*k, oy+y*k, w*k, h*k, cor, "#666", 1)
            cx, cy = ox+(x+w/2)*k, oy+(y+h/2)*k
            if h > 2*w:
                s.raw(f'<text x="{cx}" y="{cy}" font-size="11" text-anchor="middle" transform="rotate(-90 {cx} {cy})">{n}</text>')
            else: s.t(cx, cy+4, n, 9 if w < 150 or h < 40 else 11, "#333", "middle")
    s.notas(512, 480, 478, [
        "2 placas base 750×220 · 4 tiras 750×72 · 4 tiras 750×28",
        "2 laterais, 1 fundo e 1 topo 960×90",
        "1 estabilizador 500×140 · 1 deriva 200×140",
        "6 quadros 80×80 (medida interna) · 1 reforço 300×220",
        "Recorte ailerons, leme e profundor depois de colar"], "Lista de peças")
    s.notas(512, 625, 478, [
        "Tubo de carbono Ø10×8 × 1500 mm, reto (ou 2 × 750 com luva)",
        "2 tubos quadrados de alumínio 12,7×12,7×1 × 540 mm",
        "2 tiras de alumínio 15×2 × 460 mm (trem de pouso)",
        "Compensado 3 mm: 2 firewalls 90×90 colados (6 mm)",
        "Compensado 3 mm: 8 bases de motor 40×40 (4 pares = 6 mm)",
        "Compensado 3 mm: 4 placas 50×40 e 2 placas 40×40 sob a asa",
        "Calços de 10 mm, 40×40 (2), para o parafuso traseiro da barra"], "Fora do foamboard")
    s.salva("plano-de-corte.svg")


def missao():
    auw, _ = c.balanco(); m0, m5 = c.missao(auw, 0), c.missao(auw, 5); p = c.voo(auw)
    s = Svg(1000, 560, "Missão — 15 km em circuito, com o avião sempre à vista", "vista de cima e perfil de altitude")
    cx, cy, k = 235, 285, .62
    s.circ(cx, cy, 300*k, "#f3f8f3", "#999", 1.5, "3,4"); s.circ(cx, cy, 280*k, "none", CGc, 1.5, "8,5")
    s.circ(cx, cy, 200*k, "none", MOT, 3)
    s.path(f"M{cx-10},{cy-200*k} l14,0", "none", MOT, 3, 'marker-end="url(#a)"')
    s.r(cx-5, cy-5, 10, 10, AVI, AVI); s.t(cx, cy+24, "piloto + VTOL", 11, AVI, "middle", True)
    s.l(cx+7, cy, cx+200*k, cy, COT, 1); s.t(cx+70, cy-6, "200 m", 11, COT, "middle")
    s.t(cx, cy-200*k-10, "12 voltas (1.257 m cada)", 11, MOT, "middle")
    s.t(cx, cy+280*k-8, "cerca: 280 m", 10, CGc, "middle"); s.t(cx, cy+300*k+16, "limite recreativo: 300 m", 10, "#666", "middle")
    # perfil
    x0, y0, w = 500, 280, 440; Y = lambda z: y0 - z*2.6
    s.l(x0, y0, x0+w, y0); s.l(x0, y0, x0, Y(68))
    for z, n, cor in ((60, "60 m — limite recreativo", "#888"), (45, "45 m", "#888"), (30, "30 m", "#888")):
        s.l(x0, Y(z), x0+w, Y(z), "#bbb", 1, "3,4"); s.t(x0-6, Y(z)+4, n.split(" —")[0], 10, cor, "end")
    s.t(x0+w, Y(60)-5, "limite recreativo", 10, "#888", "end")
    s.path(f"M{x0+8},{y0} L{x0+8},{Y(30)} L{x0+60},{Y(45)} L{x0+370},{Y(45)} L{x0+400},{Y(30)} L{x0+430},{Y(30)} L{x0+430},{y0}", "none", MOT, 3)
    s.t(x0+14, Y(8), "sobe na vertical", 10, MOT); s.t(x0+215, Y(45)+16, "12 voltas a 14 m/s", 11, MOT, "middle"); s.t(x0+424, Y(8), "pousa na vertical", 10, MOT, "end")
    s.t(x0, y0+18, "decolagem", 10); s.t(x0+w, y0+18, "pouso", 10, anc="end")
    s.notas(500, 325, 440, [
        f"Distância: {m0['dist']/1000:.1f}".replace(".", ",") + f" km · tempo: {m0['t']/60:.0f} min sem vento",
        f"Pairado: 2 min a ~{p['hover']:.0f} W = {m0['eh']:.0f} Wh",
        f"Cruzeiro: ~{p['cruz']:.0f} W = {m0['ec']:.0f} Wh",
        f"Uso da bateria (74 Wh): {m0['uso']*100:.0f}% sem vento, {m5['uso']*100:.0f}% com 5 m/s",
        "Pouse com 25% ou mais. Limite de vento: 5 m/s."], "Tempo e energia (estimados)")
    s.salva("missao-perfil.svg")


def fiacao():
    s = Svg(1000, 690, "Fiação — QuadPlane com SpeedyBee F405 WING Mini", "vermelho = potência · azul = sinal · verde = dados")
    P = "#c00"
    s.r(40, 85, 150, 56, "#efe", AVI, 2); s.t(115, 108, "LiPo 4S 5000 mAh", 12, AVI, "middle", True); s.t(115, 126, "≥ 30C · XT60", 10, AVI, "middle")
    s.r(370, 75, 260, 110, "#ffd", "#c60", 2); s.t(500, 98, "SpeedyBee F405 WING Mini", 13, "#c60", "middle", True)
    s.t(500, 118, "sensor de corrente: 90 A contínuos", 10, "#666", "middle"); s.t(500, 134, "BEC de servos 4,5 A em 5 V · 12 saídas", 10, "#666", "middle")
    s.t(500, 150, "Wi-Fi para configuração no solo", 10, "#666", "middle")
    s.l(190, 113, 370, 113, P, 4); s.t(280, 105, "bateria → placa (14 AWG)", 10, P, "middle")
    s.path("M370,165 L30,165 L30,575", "none", P, 4); s.t(200, 158, "saída de potência da placa → 5 ESCs", 10, P, "middle")
    linhas = [("M1 frente-direita", "anti-horário", 33), ("M2 trás-esquerda", "anti-horário", 34),
              ("M3 frente-esquerda", "horário", 35), ("M4 trás-direita", "horário", 36), ("Cruzeiro (nariz)", "2216 900 KV", 70)]
    for i, (n, g, fn) in enumerate(linhas):
        y = 200 + 82*i; cor = MOT if i < 4 else "#c80"
        s.l(30, y+25, 60, y+25, P, 3); s.r(60, y, 110, 50, "#fff", cor)
        s.t(115, y+22, "ESC 45 A" if i < 4 else "ESC 40 A", 11, cor, "middle"); s.t(115, y+38, "DShot300" if i < 4 else "PWM 50 Hz", 10, "#666", "middle")
        s.l(170, y+15, 200, y+15, cor); s.circ(222, y+15, 21, "#fff", cor, 2); s.t(222, y+19, f"M{i+1}" if i < 4 else "2216", 11, cor, "middle", True)
        s.t(252, y+11, n, 11, cor, bold=True); s.t(252, y+25, g, 10, "#666")
        x = 400 + 22*i
        s.path(f"M{x},185 L{x},{y+42} L170,{y+42}", "none", MOT, 1.5); s.t(200, y+56, f"S{i+1} · função {fn}", 10, MOT)
    for i, (n, fn, x) in enumerate((("S6 aileron esquerdo", 4, 540), ("S7 aileron direito", 4, 560), ("S8 profundor", 19, 580), ("S9 leme", 21, 600))):
        y = 200 + 48*i
        s.path(f"M{x},185 L{x},{y+18} L720,{y+18}", "none", MOT, 1.5); s.r(720, y, 220, 36, "#fff", "#c60"); s.t(830, y+22, f"{n} · função {fn}", 11, "#c60", "middle")
    for i, (n, d) in enumerate((("Receptor FS-iA6B", "saída iBUS → RX1 (SERIAL1)"), ("GPS BN-880", "TX/RX → UART3 (SERIAL3)"),
                                ("Bússola do BN-880", "SDA/SCL → I2C"), ("Pitot MS4525DO", "SDA/SCL → I2C (mesmo barramento)"))):
        y = 410 + 48*i
        s.l(620, y+18, 720, y+18, AVI, 1.5); s.r(720, y, 220, 38, "#eef6ee", AVI); s.t(830, y+16, n, 11, AVI, "middle", True); s.t(830, y+31, d, 10, "#666", "middle")
    s.path("M620,185 L620,572", "none", AVI, 1.5)
    s.notas(40, 610, 900, [
        "Todos os ESCs saem da placa, para o sensor medir a corrente total. Capacitor de 470–1000 µF / 35 V na entrada da bateria.",
        "Só o BEC da placa alimenta os servos: retire o fio +5 V (vermelho do meio) do conector do ESC de cruzeiro."])
    s.salva("fiacao.svg")


if __name__ == "__main__":
    for f in (vista_superior, perfil, fuselagem, plano_corte, missao, fiacao): f()
    print("Desenhos gerados em", OUT)
