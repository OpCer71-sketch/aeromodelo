#!/usr/bin/env python3
"""Fonte única das medidas do projeto + cálculos de peso, CG, voo e energia.

Uso:  python3 ferramentas/calculos.py
Mude um valor aqui, rode de novo, e depois rode desenhos.py e gerar_manual.py.
Medidas em mm (x = distância a partir da face dianteira do firewall), massas em g.
"""
from math import pi, sqrt, sin, cos, hypot

G, RHO = 9.81, 1.225

# ---------------------------------------------------------------- geometria
ENVERGADURA, CORDA = 1500, 220
ASA_X = 200                 # bordo de ataque (BA) da asa
CG_ALVO = 66                # mm atrás do BA (30% da corda)
CG_MAX = 73                 # limite traseiro (33%)
DEGRAU = 110                # KFm-2: a parte GROSSA é a da frente, até 50% da corda
LONGARINA = 77              # centro do tubo, 35% da corda
AILERON_INI, AILERON_ENV, AILERON_CORDA = 320, 400, 45
FUS_COMP, FUS_LADO, FUS_CAUDA = 960, 90, 50
EST_ENV, EST_CORDA = 500, 140
DER_ALT, DER_CORDA = 200, 140
BARRA_Y, MOTOR_DX = 280, 240          # motores a ±240 mm do CG
BARRA_COMP, BARRA_LADO, BARRA_PAREDE = 540, 12.7, 1.0
INCLINACAO_MOTOR = 3                  # graus para FORA (só com Q_FRAME_TYPE = 1); dá força de guinada
HELICE_V, HELICE_C = 152.4, 228.6     # 6" e 9"
TREM_ALT, TREM_BITOLA = 110, 300
CG_X = ASA_X + CG_ALVO
EST_X = FUS_COMP - EST_CORDA          # BA do estabilizador

# ---------------------------------------------------------------- hipóteses
FOAM = 500          # g/m² do foamboard 5 mm com papel — PESE A SUA PLACA
BATERIA_WH, BATERIA_G = 74.0, 500     # LiPo 4S 5000 mAh
EMPUXO_MOTOR = 1400                   # g por motor: 2306 2400 KV, 6×3,5, 4S (ver docs/01)
EFIC_HOVER = 0.43                     # do mesmo ensaio: 532 g com 133 W por motor
DOWNLOAD = 1.08                       # empuxo extra pelo sopro sobre a célula
CD0, OSWALD, EFIC_CRUZ, AVIONICA_W = 0.055, 0.75, 0.50, 6
CLMAX = 1.0
V_CRUZ = 14.0
RAIO, VOLTAS = 200, 12                # circuito da missão, em metros


def foam(area_mm2, camadas=1):
    return area_mm2 * 1e-6 * FOAM * camadas


def massas():
    """(nome, massa g, x mm) de tudo, menos a bateria."""
    barra = (BARRA_LADO**2 - (BARRA_LADO - 2*BARRA_PAREDE)**2) * BARRA_COMP * 2.7e-3
    return [
        ("Asa: placa base", foam(ENVERGADURA*CORDA), ASA_X + CORDA/2),
        ("Asa: 2 camadas dianteiras", foam(ENVERGADURA*DEGRAU, 2), ASA_X + DEGRAU/2),
        ("Tubo de carbono Ø10×8×1500", 68, ASA_X + LONGARINA),
        ("Fuselagem", foam(4*FUS_LADO*FUS_COMP*0.92), 440),
        ("Reforços internos + firewall", 60, 200),
        ("Estabilizador + deriva", foam(EST_ENV*EST_CORDA + DER_ALT*DER_CORDA), EST_X + 75),
        ("2 barras de alumínio", 2*barra, CG_X),
        ("4 suportes de motor + placas + parafusos", 70, CG_X + 10),
        ("4 motores verticais", 4*33, CG_X),
        ("4 hélices 6\"", 20, CG_X),
        ("4 ESCs verticais", 40, ASA_X + 100),
        ("Motor de cruzeiro 2216 + hélice 9\"", 80, -20),
        ("ESC de cruzeiro 40 A", 35, 60),
        ("FC + GPS + receptor + pitot", 75, CG_X),
        ("Fiação e conectores", 120, 250),
        ("2 servos de aileron", 28, ASA_X + 145),
        ("2 servos de cauda + varetas", 40, 540),
        ("Trem de pouso", 85, CG_X),
        ("Cola, fita, velcro, tampa", 100, 330),
    ]


def balanco():
    m = sum(a[1] for a in massas()); mx = sum(a[1]*a[2] for a in massas())
    x_bat = ((m + BATERIA_G)*CG_X - mx) / BATERIA_G
    return m + BATERIA_G, x_bat


def estabilidade():
    S, St = ENVERGADURA*CORDA, EST_ENV*EST_CORDA
    braco = EST_X + EST_CORDA/4 - CG_X
    vh = St*braco/(S*CORDA)
    ar, art = ENVERGADURA/CORDA, EST_ENV/EST_CORDA
    a, at = 2*pi/(1+2/ar), 2*pi/(1+2/art)
    pn = 0.25 + 0.9*vh*(at/a)*(1 - 2*a/(pi*ar)) - 0.05     # -0,05: fuselagem
    vv = DER_ALT*DER_CORDA*braco/(S*ENVERGADURA)
    return dict(braco=braco, vh=vh, vv=vv, pn=pn, margem=pn - CG_ALVO/CORDA)


def voo(auw_g):
    W, S = auw_g/1000*G, ENVERGADURA*CORDA*1e-6
    area = 4*pi*(HELICE_V/2000)**2
    T = W*DOWNLOAD
    hover = T**1.5/sqrt(2*RHO*area)/EFIC_HOVER
    q = 0.5*RHO*V_CRUZ**2
    cl = W/(q*S)
    cd = CD0 + cl**2/(pi*ENVERGADURA/CORDA*OSWALD)
    cruz = q*S*cd*V_CRUZ/EFIC_CRUZ + AVIONICA_W
    return dict(estol=sqrt(2*W/(RHO*S*CLMAX)), cl=cl, ld=cl/cd, hover=hover, cruz=cruz,
                carga=auw_g/(S*100), tw=4*EMPUXO_MOTOR/auw_g)


def fator_vento(w, v=V_CRUZ, n=720):
    """Tempo de uma volta com vento w ÷ tempo sem vento (velocidade do ar constante)."""
    s = 0
    for i in range(n):
        a = 2*pi*i/n
        s += v/(w*cos(a) + sqrt(v*v - (w*sin(a))**2))
    return s/n


def missao(auw_g, w=0, t_hover=120):
    p = voo(auw_g)
    dist = 2*pi*RAIO*VOLTAS
    t = dist/V_CRUZ*fator_vento(w)
    eh, ec = p["hover"]*t_hover/3600, p["cruz"]*t/3600
    return dict(dist=dist, t=t + t_hover, eh=eh, ec=ec, uso=(eh+ec)/BATERIA_WH)


def flexao_barra(F=5.2, L=MOTOR_DX - CG_ALVO + LONGARINA - 15):
    """Compara o balanço da barra (motor até o 1º parafuso) em voo pairado."""
    E = 69000
    out = {}
    for nome, I, c in (("barra chata 15×3", 15*3**3/12, 1.5),
                       ("tubo quadrado 12,7×1", (12.7**4-10.7**4)/12, 6.35)):
        k = 3*E*I/L**3
        out[nome] = dict(flecha=F/k, angulo=F*L*L/(2*E*I)*180/pi,
                         freq=sqrt(k*1000/0.055)/(2*pi), tensao=2*F*L*c/I)
    return L, out


def relatorio():
    auw, xb = balanco(); e = estabilidade(); p = voo(auw)
    print("PESO E BALANÇO")
    for n, m, x in massas(): print(f"  {n:<44}{m:6.0f} g   x={x:5.0f} mm")
    print(f"  {'Bateria LiPo 4S 5000':<44}{BATERIA_G:6.0f} g   x={xb:5.0f} mm  <- centro da bateria p/ CG de {CG_ALVO} mm")
    print(f"  PESO DE DECOLAGEM: {auw:.0f} g · carga alar {p['carga']:.0f} g/dm²\n")
    print("ESTABILIDADE")
    print(f"  braço de cauda {e['braco']:.0f} mm · Vh {e['vh']:.2f} · Vv {e['vv']:.3f}")
    print(f"  ponto neutro ~{e['pn']*100:.0f}% · margem estática ~{e['margem']*100:.0f}% (alvo 8-15%)")
    fr = ASA_X - 0 - (CG_X - MOTOR_DX)
    tr = CG_X + MOTOR_DX - ASA_X - CORDA
    print(f"  motores: {fr:.0f} mm à frente do BA, {tr:.0f} mm atrás do BF; folga hélice-asa {tr-HELICE_V/2:.0f} mm\n")
    print("VOO")
    print(f"  estol {p['estol']:.1f} m/s · cruzeiro {V_CRUZ} m/s (CL {p['cl']:.2f}, L/D {p['ld']:.1f})")
    print(f"  pairado {p['hover']:.0f} W = {p['hover']/14.8:.0f} A · cruzeiro {p['cruz']:.0f} W = {p['cruz']/14.8:.1f} A")
    print(f"  empuxo/peso vertical {p['tw']:.2f} (mínimo 1,5; ideal ≥1,8)")
    print(f"  4S2P de células 3500 mAh: {p['hover']/14.8/2:.0f} A por célula (limite típico 8-10 A) -> NÃO SERVE\n")
    print("MISSÃO DE 15 km (circuito)")
    for w in (0, 3, 5, 8):
        m = missao(auw, w)
        print(f"  vento {w} m/s: {m['dist']/1000:.1f} km em {m['t']/60:.0f} min · {m['eh']:.0f}+{m['ec']:.0f} Wh = {m['uso']*100:.0f}% da bateria")
    L, f = flexao_barra()
    print(f"\nBARRA DO MOTOR (balanço de {L} mm)")
    for n, d in f.items():
        print(f"  {n:<22} flecha {d['flecha']:.1f} mm · inclina {d['angulo']:.1f}° · 1ª freq. {d['freq']:.0f} Hz · tensão a 2 g {d['tensao']:.0f} MPa")


if __name__ == "__main__":
    relatorio()
