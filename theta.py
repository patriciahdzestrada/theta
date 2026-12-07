import numpy as np
import pandas as pd
from pathlib import Path
from collections import defaultdict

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