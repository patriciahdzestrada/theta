from theta import maximo_por_usuario_y_finde

def test_maximo_por_usuario_y_finde():
    lecturas = [
        {"user_id": "U1", "kwh": 12.4, "es_fin_de_semana": False},
        {"user_id": "U1", "kwh": 18.9, "es_fin_de_semana": True},
        {"user_id": "U1", "kwh": 14.1, "es_fin_de_semana": False},
        {"user_id": "U2", "kwh": 22.0, "es_fin_de_semana": True},
        {"user_id": "U2", "kwh": 9.5, "es_fin_de_semana": False},
        {"user_id": "U2", "kwh": 11.2, "es_fin_de_semana": False},
    ]
    datos = maximo_por_usuario_y_finde(lecturas)

    assert datos is not None
    assert not datos.empty


