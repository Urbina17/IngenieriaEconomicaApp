import pandas as pd
def calc(C, i, t):
    # i: tasa anual, t: años (puede ser fraccional)
    I = C * i * t
    M = C + I
    return I, M

def table(C, i, t_years):
    rows = []
    for year in range(1, t_years+1):
        I = C * i * year
        M = C + I
        rows.append({'Periodo': year, 'Interes acumulado': I, 'Monto': M})
    return pd.DataFrame(rows)
