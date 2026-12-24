#!/usr/bin/env python3
"""Junta os .md em AEROMODELO-VTOL.html e .pdf.  Requer: python3-markdown e google-chrome."""
import re, subprocess, sys, tempfile
from pathlib import Path
import markdown

R = Path(__file__).resolve().parent.parent
FONTES = [R/"PROJETO.md", *sorted((R/"docs").glob("0*.md"))]
CSS = """
@page{size:A4;margin:17mm 16mm} *{box-sizing:border-box}
body{font:10.5pt/1.5 "DejaVu Sans",sans-serif;color:#222;margin:0 auto;max-width:900px}
h1{font-size:19pt;color:#134;border-bottom:3px solid #134;padding-bottom:4px;break-before:page}
h2{font-size:13.5pt;color:#245;margin:1.4em 0 .5em;break-after:avoid}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:9.3pt}
th,td{border:1px solid #bbb;padding:4px 7px;text-align:left;vertical-align:top} th{background:#eaf0f6} tr{break-inside:avoid}
img{max-width:100%;max-height:225mm;border:1px solid #ccc;display:block;margin:12px auto;break-inside:avoid}
code{font:9pt "DejaVu Sans Mono",monospace;background:#f2f2f2;padding:1px 3px}
pre{background:#f6f6f2;border:1px solid #ddd;padding:9px 13px;white-space:pre-wrap;break-inside:avoid} pre code{background:none;padding:0}
.capa{text-align:center;padding-top:60mm} .capa h1{border:0;font-size:28pt;break-before:auto}
.aviso{background:#fff6e6;border-left:4px solid #e90;padding:8px 12px;margin:40px auto;max-width:480px;text-align:left}
.sumario{break-before:page} .sumario a{color:#134;text-decoration:none} li{margin-bottom:3px}
"""
corpo, sumario = [], []
for i, f in enumerate(FONTES, 1):
    t = f.read_text(encoding="utf-8").replace("](../ilustracoes/", "](ilustracoes/")
    t = re.sub(r"(?m)^(?![-|\s]|\d+\.)(.+)\n(?=- )", r"\1\n\n", t)      # lista logo após parágrafo
    t = t.replace("- [ ] ", "- ☐ ")
    titulo = re.search(r"^# (.+)", t, re.M).group(1)
    t = t.replace(f"# {titulo}", f"# {i}. {titulo}", 1)
    h = markdown.markdown(t, extensions=["tables", "fenced_code", "sane_lists"])
    corpo.append(h.replace("<h1>", f'<h1 id="c{i}">', 1)); sumario.append(f'<li><a href="#c{i}">{titulo}</a></li>')
    for img in re.findall(r'src="([^"]+)"', h):
        if not (R/img).exists(): sys.exit(f"imagem ausente: {img} em {f.name}")
html = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Aeromodelo VTOL — QuadPlane 1,50 m</title><style>{CSS}</style></head><body>
<div class="capa"><h1>Aeromodelo VTOL</h1><p>QuadPlane de 1,50 m em foamboard, com ArduPilot<br>Dezembro de 2026</p>
<div class="aviso"><b>Projeto calculado e simulado, ainda não construído nem voado.</b> Siga os testes do capítulo 8 na ordem.</div></div>
<div class="sumario"><h2>Sumário</h2><ol>{''.join(sumario)}</ol></div>
{''.join(corpo)}</body></html>"""
(R/"AEROMODELO-VTOL.html").write_text(html, encoding="utf-8")
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["google-chrome", "--headless", "--disable-gpu", f"--user-data-dir={d}", "--no-pdf-header-footer",
                    f"--print-to-pdf={R/'AEROMODELO-VTOL.pdf'}", (R/"AEROMODELO-VTOL.html").as_uri()],
                   check=True, capture_output=True, timeout=60)
print("Gerados AEROMODELO-VTOL.html e .pdf")
