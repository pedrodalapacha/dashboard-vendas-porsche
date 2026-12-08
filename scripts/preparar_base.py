"""Gera data/vendas_porsche.csv a partir da planilha do desafio.

Uso: python scripts/preparar_base.py caminho/para/planilha.xlsx
Mantém só as colunas sanitizadas e descarta nomes de clientes e vendedores,
porque a base vai embutida em um HTML público.
"""
import csv
import sys
from pathlib import Path

import openpyxl

COLUNAS = {
    "id": "sale_id",
    "data_venda": "SaleDateSanitized",
    "modelo": "PorscheModelSanitized",
    "ano_modelo": "ModelYearSanitized",
    "preco_usd": "SalesPriceSanitized",
    "milhagem": "VehicleMileageSanitized",
    "pagamento": "PayMethodSanitized",
    "cidade": "CitySanitized",
    "estado": "StateSanitized",
    "status": "DeliveryStatusSanitized",
}

linhas = openpyxl.load_workbook(sys.argv[1], data_only=True).active.iter_rows(values_only=True)
cabecalho = next(linhas)
saida = Path(__file__).resolve().parent.parent / "data" / "vendas_porsche.csv"
with saida.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(COLUNAS)
    for linha in linhas:
        r = dict(zip(cabecalho, linha))
        v = {novo: r[velho] for novo, velho in COLUNAS.items()}
        v["data_venda"] = "" if v["data_venda"] == "INVALID" else str(v["data_venda"])[:10]
        v["ano_modelo"] = int(v["ano_modelo"])
        v["preco_usd"] = float(v["preco_usd"])
        v["milhagem"] = int(float(v["milhagem"]))
        w.writerow(v.values())
print(f"Gerado: {saida}")
