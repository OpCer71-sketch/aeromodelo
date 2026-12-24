#!/usr/bin/env python3
"""Gera a missão .waypoints (Mission Planner / QGroundControl) para o seu campo.

Uso:  python3 gerar_missao.py LAT LON [--voltas 12] [--raio 200] [--alt 45] [-o arquivo]
Ex.:  python3 gerar_missao.py -- -15.123456 -47.123456
LAT/LON é o ponto de decolagem, onde o piloto fica. O avião circula em volta dele.
"""
import argparse
from math import pi

p = argparse.ArgumentParser(description="Missão em círculo ao redor do piloto")
p.add_argument("lat", type=float); p.add_argument("lon", type=float)
p.add_argument("--voltas", type=int, default=12)
p.add_argument("--raio", type=int, default=200, help="metros (100 a 230)")
p.add_argument("--alt", type=int, default=45, help="metros acima da decolagem (30 a 50)")
p.add_argument("-o", "--saida", default="missao.waypoints")
a = p.parse_args()
if not (-90 <= a.lat <= 90 and -180 <= a.lon <= 180) or (a.lat == 0 and a.lon == 0):
    p.error("coordenadas inválidas")
if not 100 <= a.raio <= 230: p.error("raio fora de 100-230 m (limite recreativo: 300 m do piloto)")
if not 30 <= a.alt <= 50: p.error("altitude fora de 30-50 m (limite recreativo: 60 m)")
if not 1 <= a.voltas <= 12: p.error("voltas fora de 1-12 (mais que isso estoura a bateria)")

SOLO = min(30, a.alt)
#        frame cmd  p1       p2  p3      p4 lat    lon    alt
itens = [(0, 16,   0,        0,  0,      0, a.lat, a.lon, 0),       # home (a FC substitui ao armar)
         (3, 84,   0,        0,  0,      0, a.lat, a.lon, SOLO),    # NAV_VTOL_TAKEOFF
         (3, 178,  0,        14, -1,     0, 0,     0,     0),       # DO_CHANGE_SPEED: 14 m/s no ar
         (3, 18,   a.voltas, 0,  a.raio, 1, a.lat, a.lon, a.alt),   # NAV_LOITER_TURNS, sentido horário
         (3, 85,   0,        0,  0,      0, a.lat, a.lon, 0)]       # NAV_VTOL_LAND
with open(a.saida, "w", newline="\n") as f:
    f.write("QGC WPL 110\n")
    for i, (fr, cmd, p1, p2, p3, p4, la, lo, al) in enumerate(itens):
        f.write(f"{i}\t{int(i == 0)}\t{fr}\t{cmd}\t{p1}\t{p2}\t{p3}\t{p4}\t{la:.8f}\t{lo:.8f}\t{al}\t1\n")
print(f"{a.saida}: {a.voltas} voltas × {2*pi*a.raio:.0f} m = {a.voltas*2*pi*a.raio/1000:.1f} km a {a.alt} m")
