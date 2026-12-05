#!/usr/bin/env python3
"""Reproducible local validation of Silver -> Gold KPIs for Catman Beverages."""
import pandas as pd
import numpy as np

df = pd.read_csv("data/silver_ventas_clean.csv")
assert (df["PLAZA"] == "TOTAL MERCADO").sum() == 0, "TOTAL MERCADO must be excluded!"
assert (df["VENTAS_VALOR"] < 0).sum() == 0 and (df["VENTAS_UNIDADES"] < 0).sum() == 0

g = df.groupby(["MARCA", "ANIO"], as_index=False)[["VENTAS_VALOR", "VENTAS_UNIDADES"]].sum()
tot = df.groupby("ANIO", as_index=False)[["VENTAS_VALOR", "VENTAS_UNIDADES"]].sum().rename(
    columns={"VENTAS_VALOR": "TOT_VAL", "VENTAS_UNIDADES": "TOT_UNI"}
)
g = g.merge(tot, on="ANIO")
g["SHARE_VALOR_PCT"] = g["VENTAS_VALOR"] / g["TOT_VAL"] * 100
g["PRECIO_PROMEDIO"] = np.where(g["VENTAS_UNIDADES"] > 0, g["VENTAS_VALOR"] / g["VENTAS_UNIDADES"], np.nan)
print(g.sort_values(["ANIO", "VENTAS_VALOR"], ascending=[False, False]).to_string(index=False))
