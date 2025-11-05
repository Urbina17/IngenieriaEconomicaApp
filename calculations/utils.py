def parse_float(val, name='valor'):
    try:
        return float(val)
    except Exception:
        raise ValueError(f'{name} debe ser un número válido.')

def parse_positive_float(val, name='valor'):
    v = parse_float(val, name)
    if v < 0:
        raise ValueError(f'{name} debe ser mayor o igual a 0.')
    return v

def parse_positive_int(val, name='valor'):
    try:
        iv = int(float(val))
    except Exception:
        raise ValueError(f'{name} debe ser un entero válido.')
    if iv < 0:
        raise ValueError(f'{name} debe ser mayor o igual a 0.')
    return iv

def time_to_years(time_value, unidad):
    unidad = unidad.lower()
    if unidad.startswith('a'):  # años
        return float(time_value)
    if unidad.startswith('m'):  # meses
        return float(time_value) / 12.0
    if unidad.startswith('d'):  # dias
        return float(time_value) / 365.0
    # default fallback
    return float(time_value)
