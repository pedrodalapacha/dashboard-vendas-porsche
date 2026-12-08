"""Monta o index.html (arquivo único): template + dados + fontes embutidas.

Uso: python scripts/gerar_dashboard.py [pasta_com_os_woff2_da_fonte_Barlow]
Fontes: pacote npm @fontsource/barlow (licença OFL).
"""
import base64
import csv
import json
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
with (raiz / "data" / "vendas_porsche.csv").open(encoding="utf-8") as f:
    vendas = list(csv.DictReader(f))
for v in vendas:
    for campo in ("id", "ano_modelo", "milhagem"):
        v[campo] = int(v[campo])
    v["preco_usd"] = float(v["preco_usd"])

with (raiz / "data" / "fotos.csv").open(encoding="utf-8") as f:
    fotos = {r.pop("modelo"): r for r in csv.DictReader(f, delimiter="|")}
faltando = {v["modelo"] for v in vendas} - set(fotos)
assert not faltando, f"Modelos sem foto: {faltando}"

fontes = ""
if len(sys.argv) > 1:
    for peso in (400, 500):
        b = (Path(sys.argv[1]) / f"barlow-latin-{peso}-normal.woff2").read_bytes()
        fontes += (
            "@font-face{font-family:'Barlow';font-style:normal;"
            f"font-weight:{peso};font-display:swap;"
            f"src:url(data:font/woff2;base64,{base64.b64encode(b).decode()}) format('woff2')}}\n"
        )

html = (raiz / "src" / "template.html").read_text(encoding="utf-8")
html = html.replace("/*__FONTES__*/", fontes)
html = html.replace("/*__DADOS__*/[]", json.dumps(vendas, ensure_ascii=False, separators=(",", ":")))
html = html.replace("/*__FOTOS__*/{}", json.dumps(fotos, ensure_ascii=False, separators=(",", ":")))
(raiz / "index.html").write_text(html, encoding="utf-8")
print("Gerado: index.html")
