import pandas as pd
def calc(C, tasa_nominal, n_per_year, years):
    # tasa_nominal: tasa anual nominal (ej 0.12), n_per_year: capitalizaciones por año
    tasa_periodica = tasa_nominal / n_per_year
    total_periods = int(n_per_year * years)
    monto = C * (1 + tasa_periodica)**total_periods
    return monto, tasa_periodica

def table(C, tasa_nominal, n_per_year, years):
    rows = []
    tasa_periodica = tasa_nominal / n_per_year
    total_periods = int(n_per_year * years)
    P = C
    for p in range(1, total_periods+1):
        P = P * (1 + tasa_periodica)
        rows.append({'Periodo': p, 'Valor': P})
    import pandas as pd
    return pd.DataFrame(rows)
