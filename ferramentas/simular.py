#!/usr/bin/env python3
"""Voa a missão no simulador oficial (SITL) do ArduPlane, com a massa, a asa e os motores deste projeto.

Preparo (Linux x86-64):
  python3 -m venv venv && venv/bin/pip install pymavlink
  curl -O https://firmware.ardupilot.org/Plane/stable/SITL_x86_64_linux_gnu/arduplane && chmod +x arduplane
Uso:
  venv/bin/python ferramentas/simular.py ./arduplane [cenario ...]
Sem cenários, roda todos, dois por vez (cerca de 15 minutos). O modelo vem de calculos.py; os parâmetros, de quadplane.param.
"""
import json, math, os, socket, struct, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.environ["MAVLINK20"] = "1"
from pymavlink import mavutil
sys.path.insert(0, str(Path(__file__).resolve().parent))
import calculos as c

R = Path(__file__).resolve().parent.parent
LAT, LON = -15.0, -47.0            # ponto fictício
G = 9.81
EMPUXO_CRUZ = 7.0                  # N do motor do nariz a 14 m/s, acelerador no máximo

# vento m/s, turbulência, voltas (12 = missão completa), altitude do campo m, peso extra g,
# pitot=0 usa a velocidade estimada, evento = (nome, segundos após entrar no circuito).
# Sem vento nenhum o modelo do SITL cria uma guinada falsa na subida; por isso o mínimo é 2 m/s.
CENARIOS = {
    "missao_vento2":   dict(vento=2, voltas=12),
    "missao_vento5":   dict(vento=5, turb=1, voltas=12),
    "vento8":          dict(vento=8, turb=1.5),
    "sem_pitot":       dict(vento=5, turb=1, pitot=0),
    "campo1000m":      dict(vento=5, turb=1, alt=1000),
    "pesado2300":      dict(vento=5, turb=1, extra=170),
    "perda_radio":     dict(vento=5, turb=1, voltas=6, evento=("radio", 60)),
    "bateria_baixa":   dict(vento=5, turb=1, voltas=6, evento=("bat_baixa", 60)),
    "bateria_critica": dict(vento=5, turb=1, voltas=6, evento=("bat_critica", 60)),
    "motor_nariz":     dict(vento=5, turb=1, voltas=6, evento=("motor_nariz", 60)),
}

def modelo(massa_kg):
    """Coeficientes para SIM_Plane/SIM_QuadPlane. O SITL trata os momentos aerodinâmicos
    como aceleração (inércia 1), por isso eles são divididos aqui pela inércia."""
    s, b, cc = c.ENVERGADURA*c.CORDA*1e-6, c.ENVERGADURA/1000, c.CORDA/1000
    e = c.estabilidade()
    ar, arh = b/cc, c.EST_ENV/c.EST_CORDA
    a, ah, av = 2*math.pi/(1+2/ar), 2*math.pi/(1+2/arh), 3.3
    ix, iy, iz = 0.105, 0.070, 0.160                      # kg·m², somados a partir das massas
    da, de = math.radians(25), math.radians(20)
    y0, y1 = c.AILERON_INI/1000, (c.AILERON_INI + c.AILERON_ENV)/1000
    cl0 = 0.15
    tmax = 4*c.EMPUXO_MOTOR/1000*G*1.10                   # tabela a ~16 V -> bateria cheia, 16,8 V
    ref = massa_kg/1.5                                    # o SITL multiplica a massa por 1,5
    pot = c.voo(massa_kg*1000)["hover"]
    m = dict(
        s=s, b=b, c=cc, c_lift_0=cl0, c_lift_a=a, oswald=c.OSWALD, c_drag_p=c.CD0,
        alpha_stall=0.32, mcoeff=15.0,          # estol gradual, CLmáx ~1,0 a 14°
        c_lift_deltae=0.0,
        c_y_b=-0.30, c_y_deltar=-0.05,
        c_l_p=-0.50/ix, c_l_b=-0.04/ix, c_l_r=0.10/ix, c_l_deltar=-0.004/ix,
        c_l_deltaa=2*a*0.4/(s*b)*cc*(y1**2 - y0**2)/2*da/ix,
        c_m_0=e["margem"]*a*math.radians(4)/iy, c_m_a=-e["margem"]*a/iy, c_m_q=-12.0/iy,
        c_m_deltae=e["vh"]*ah*0.6*de/iy,
        c_n_b=0.05/iz, c_n_p=-0.03/iz, c_n_r=-0.09/iz, c_n_deltar=e["vv"]*av*0.6*da/iz,
        CGOffset=[0.0, 0.0, 0.0],
        mass=ref, diagonal_size=0.37, refAlt=0.0, refVoltage=15.0, refSpd=15.0, refAngle=45.0,
        refCurrent=pot/massa_kg*ref/15.0, maxVoltage=16.8, battCapacityAh=5.0, refBatRes=0.02,
        propExpo=0.65, hoverThrOut=ref*G/tmax, pwmMin=1000.0, pwmMax=2000.0, spin_min=0.15, spin_max=0.95,
        disc_area=4*math.pi*(c.HELICE_V/2000)**2, moment_inertia=[ix, iy, iz], num_motors=4.0)
    x, y = c.MOTOR_DX/1000, c.BARRA_Y/1000
    for i, (px, py) in enumerate(((x, y), (-x, -y), (x, -y), (-x, y)), 1):
        m[f"motor{i}_position"] = [px, py, 0.0]
        inc = math.radians(c.INCLINACAO_MOTOR)               # para fora: soma força ao torque de guinada
        m[f"motor{i}_vector"] = [0.0, math.copysign(math.sin(inc), py), -math.cos(inc)]
    return {k: ([float(q) for q in v] if isinstance(v, list) else float(v)) for k, v in m.items()}


# O simulador tem saídas fixas (1 aileron, 2 profundor, 3 acelerador, 4 leme, 5-8 motores),
# por isso SERVOn_FUNCTION é remapeado aqui; a pinagem real precisa ser testada em bancada.
def ajustes(cen):
    p = {"FLTMODE1": 19, "FLTMODE4": 11, "FLTMODE6": 10, "ARSPD_USE": cen.get("pitot", 1), "Q_ASSIST_SPEED": 11 if cen.get("pitot", 1) else 7,       # modos da fase de missão (docs/05)
         "SERVO1_FUNCTION": 4, "SERVO2_FUNCTION": 19, "SERVO3_FUNCTION": 70, "SERVO4_FUNCTION": 21,
         "SERVO5_FUNCTION": 33, "SERVO6_FUNCTION": 34, "SERVO7_FUNCTION": 35, "SERVO8_FUNCTION": 36, "SERVO9_FUNCTION": 0,
         "Q_M_PWM_TYPE": 0, "Q_M_PWM_MIN": 1000, "Q_M_PWM_MAX": 2000,
         "SERVO3_MIN": 1000, "SERVO3_TRIM": 1000, "SERVO3_MAX": round(1000 + 1000*EMPUXO_CRUZ/(2*G/0.7)),
         "RC3_MIN": 1000, "RC3_MAX": 2000, "RC3_TRIM": 1000, "ARSPD_TYPE": 100, "SERIAL1_PROTOCOL": 2,
         "INS_GYR_CAL": 0, "SIM_RATE_HZ": 600, "EK3_IMU_MASK": 1, "LOG_BACKEND_TYPE": 0, "SIM_WIND_DIR": 90, "SIM_WIND_SPD": cen.get("vento", 0), "SIM_WIND_TURB": cen.get("turb", 0),
         "COMPASS_OFS_X": 5, "COMPASS_OFS_Y": 13, "COMPASS_OFS_Z": -18, "COMPASS_OFS2_X": 5, "COMPASS_OFS2_Y": 13,
         "COMPASS_OFS2_Z": -18, "COMPASS_OFS3_X": 5, "COMPASS_OFS3_Y": 13, "COMPASS_OFS3_Z": -18}
    for n in ("", "2"):
        for e in "XYZ":
            p[f"INS_ACC{n}OFFS_{e}"] = 0.001; p[f"INS_ACC{n}SCAL_{e}"] = 1.001
    return "".join(f"{k},{v}\n" for k, v in p.items())


class Radio(threading.Thread):
    """Envia os canais do rádio ao simulador (UDP), como faria o receptor."""
    def __init__(self, porta):
        super().__init__(daemon=True)
        self.porta, self.ch, self.vivo = porta, [1500, 1500, 1000, 1500, 2000, 1500, 1500, 1500], True   # canal 5 em cima
    def run(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        while self.vivo:
            s.sendto(struct.pack("<8H", *self.ch), ("127.0.0.1", self.porta)); time.sleep(0.01)


def voar(nome, binario, inst, rapidez=40, voltas=None, verboso=False):
    cen = CENARIOS[nome]; voltas = voltas or cen.get("voltas", 3)
    d = Path(tempfile.mkdtemp(prefix=f"sitl-{nome}-"))
    massa = (c.balanco()[0] + cen.get("extra", 0))/1000
    (d/"aviao.json").write_text(json.dumps(modelo(massa), indent=1))
    (d/"sim.param").write_text(ajustes(cen))
    subprocess.run([sys.executable, str(R/"ferramentas/gerar_missao.py"), "-o", str(d/"m.waypoints"), "--voltas", str(voltas), "--", str(LAT), str(LON)],
                   check=True, capture_output=True)
    log = open(d/"saida.txt", "w")
    proc = subprocess.Popen([str(Path(binario).resolve()), "--model", "quadplane:aviao.json", "--speedup", str(rapidez), "-I", str(inst),
                             "--home", f"{LAT},{LON},{cen.get('alt', 0)},0", "--defaults", f"{R/'ardupilot/quadplane.param'},sim.param", "-w"],
                            cwd=d, stdout=log, stderr=log, stdin=subprocess.DEVNULL)
    radio = Radio(5501 + 10*inst); radio.start()
    r = dict(nome=nome, ok=False, msgs=[], alt_max=0, dist_max=0, v_min=99, incl_max=0, pasta=str(d))
    try:
        for _ in range(60):
            try:
                m = mavutil.mavlink_connection(f"tcp:127.0.0.1:{5760 + 10*inst}", retries=1); break
            except OSError: time.sleep(0.5)
        m.wait_heartbeat(timeout=30)
        m.mav.request_data_stream_send(1, 1, 0, 4, 1)
        def ler(tipo, t=20): return m.recv_match(type=tipo, blocking=True, timeout=t)
        def pset(n, v):
            for _ in range(5):
                m.mav.param_set_send(1, 1, n.encode(), v, 9)
                x = m.recv_match(type="PARAM_VALUE", condition=f"PARAM_VALUE.param_id=='{n}'", blocking=True, timeout=2)
                if x: return
            raise RuntimeError(f"parâmetro {n} não aceito")
        itens = [l.split("\t") for l in (d/"m.waypoints").read_text().splitlines()[1:]]
        for _ in range(20):                                   # a placa recusa a missão enquanto inicializa
            m.mav.mission_count_send(1, 1, len(itens)); ack = None
            while ack is None:
                q = m.recv_match(type=["MISSION_REQUEST", "MISSION_REQUEST_INT", "MISSION_ACK"], blocking=True, timeout=5)
                if q is None: break
                if q.get_type() == "MISSION_ACK":
                    if q.type == 13: continue                 # item repetido: o simulador corre mais que este script
                    ack = q.type; break
                i = itens[q.seq]
                m.mav.mission_item_int_send(1, 1, q.seq, int(i[2]), int(i[3]), 0, 1, *map(float, i[4:8]),
                                            int(float(i[8])*1e7), int(float(i[9])*1e7), float(i[10]))
            if ack == 0: break
            time.sleep(0.5)
        else: raise RuntimeError(f"missão não foi aceita (resposta {ack})")
        t_sim = armado = circuito = pousou = None
        evento, tent = cen.get("evento"), 0
        eh = ec = 0.0; t_ant = None; q_ativo = 0.0; vs = []; relog = time.time(); fwd = 0; desc = 0; alt = 0; v_asa = []
        while time.time() - relog < 480:
            x = m.recv_match(blocking=True, timeout=20)
            if x is None: raise RuntimeError("simulador parou de responder")
            t = x.get_type()
            if t == "STATUSTEXT":
                r["msgs"].append(f"{(t_sim or 0):.0f}s {x.text}")
                if verboso: print(nome, r["msgs"][-1], flush=True)
            elif t == "SYSTEM_TIME": t_sim = x.time_boot_ms/1000
            elif t == "HEARTBEAT" and x.type != 6:
                on = bool(x.base_mode & 128)
                if not armado and t_sim and t_sim > 25 and tent < 40:
                    tent += 1
                    if x.custom_mode != 10: m.mav.command_long_send(1, 1, 176, 0, 1, 10, 0, 0, 0, 0, 0)
                    else: radio.ch[6] = 2000 if tent % 4 else 1500         # chave armar/parar, como no rádio real
                if on and not armado: armado = t_sim; radio.ch[2] = 1500
                if armado and not on: pousou = t_sim; break
            elif t == "SERVO_OUTPUT_RAW" and armado:
                agora = x.time_usec/1e6
                fwd = max(0, (x.servo3_raw - 1000)/1000)*(2*G/0.7)          # N
                quad = [max(0, min(1, (p - 1150)/800)) for p in (x.servo5_raw, x.servo6_raw, x.servo7_raw, x.servo8_raw)]
                if t_ant and 0 < agora - t_ant < 5:
                    dt = agora - t_ant
                    emp = sum(0.35*q + 0.65*q*q for q in quad)*c.EMPUXO_MOTOR/1000*G*1.05    # N
                    eh += emp*c.voo(massa*1000)["hover"]/(massa*G)*dt/3600
                    ec += (fwd*max(vs[-1] if vs else 0, 5)/c.EFIC_CRUZ + c.AVIONICA_W)*dt/3600
                    if emp > 2: q_ativo += dt
                t_ant = agora
                r["_quad"] = sum(quad)
            elif t == "GLOBAL_POSITION_INT" and armado:
                alt = x.relative_alt/1000
                dy = (x.lat/1e7 - LAT)*111320; dx = (x.lon/1e7 - LON)*111320*math.cos(math.radians(LAT))
                dist = math.hypot(dx, dy)
                r["alt_max"] = max(r["alt_max"], alt); r["dist_max"] = max(r["dist_max"], dist)
                if alt < 1.5: desc = max(desc, x.vz/100) if alt > 0.3 else desc
                r["pouso_a"] = dist
            elif t == "VFR_HUD" and armado:
                vs.append(x.airspeed)
                if r.get("_quad", 9) == 0 and alt > 20: v_asa.append(x.airspeed)
            elif t == "ATTITUDE" and armado and alt > 1: r["incl_max"] = max(r["incl_max"], abs(math.degrees(x.roll)))
            elif t == "MISSION_CURRENT" and armado and x.seq >= 3 and circuito is None: circuito = t_sim
            if evento and circuito and t_sim - circuito > evento[1]:
                e = evento[0]; r["msgs"].append(f"{t_sim:.0f}s >>> EVENTO {e}")
                if e == "radio": radio.vivo = False; pset("SIM_RC_FAIL", 1)
                if e == "bat_baixa": pset("SIM_BATT_VOLTAGE", 13.8)
                if e == "bat_critica": pset("SIM_BATT_VOLTAGE", 13.0)
                if e == "motor_nariz": pset("SERVO3_FUNCTION", 0)
                r["t_evento"] = t_sim; evento = None
        r.update(ok=pousou is not None, tempo=(pousou or t_sim or 0) - (armado or 0), eh=eh, ec=ec, uso=(eh+ec)/c.BATERIA_WH,
                 t_quad=q_ativo, desc=desc, massa=massa*1000)
        if v_asa: r["v_min"] = min(v_asa[20:] or v_asa); r["v_med"] = sum(v_asa)/len(v_asa)
        if "t_evento" in r and pousou: r["t_volta"] = pousou - r["t_evento"]
    except Exception as ex:
        r["erro"] = f"{type(ex).__name__}: {ex}"
    finally:
        radio.vivo = False; proc.kill(); proc.wait(); log.close()
    return r


def main():
    binario, *nomes = sys.argv[1:] or sys.exit(__doc__)
    nomes = nomes or list(CENARIOS)
    with ThreadPoolExecutor(2) as ex:
        res = list(ex.map(lambda p: voar(p[1], binario, p[0]), enumerate(nomes, int(os.environ.get("INST", 0)))))
    print(f"{'cenário':<16}{'pousou':>7}{'min':>6}{'alt máx':>9}{'dist máx':>9}{'v mín':>7}{'v méd':>7}{'incl':>6}{'t quad':>8}{'Wh':>10}{'bat':>6}{'a casa':>8}{'desc':>6}")
    for r in res:
        if "erro" in r: print(f"{r['nome']:<16} ERRO {r['erro']}  ({r['pasta']})"); continue
        print(f"{r['nome']:<16}{'sim' if r['ok'] else 'NÃO':>7}{r['tempo']/60:6.1f}{r['alt_max']:9.1f}{r['dist_max']:9.0f}{r['v_min']:7.1f}{r.get('v_med',0):7.1f}"
              f"{r['incl_max']:6.0f}{r['t_quad']:8.0f}{r['eh']:5.1f}+{r['ec']:4.1f}{r['uso']*100:5.0f}%{r.get('pouso_a',0):8.1f}{r['desc']:6.1f}")
    Path(tempfile.gettempdir(), f"simulacao-{nomes[0]}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    return 0 if all(r["ok"] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
