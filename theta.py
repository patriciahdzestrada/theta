import numpy as np
import pandas as pd
from pathlib import Path

lecturas = [
    {"user_id": "U1", "kwh": 12.4, "es_fin_de_semana": False},
    {"user_id": "U1", "kwh": 18.9, "es_fin_de_semana": True},
    {"user_id": "U1", "kwh": 14.1, "es_fin_de_semana": False},
    {"user_id": "U2", "kwh": 22.0, "es_fin_de_semana": True},
    {"user_id": "U2", "kwh": 9.5, "es_fin_de_semana": False},
    {"user_id": "U2", "kwh": 11.2, "es_fin_de_semana": False},
]

def maximo_por_usuario_y_finde(lecturas):
    etl=defaultdict(list)
    final={}
    for i in lecturas:
        user_id=i["user_id"]
        kwh=float(i["kwh"])
        finde=i["es_fin_de_semana"]
        etl[(user_id, finde)].append(kwh)

        for usuario, kwh in etl.items():
            maximo=np.max(kwh)
            final[usuario]=maximo
    return final