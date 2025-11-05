def present_value_ordinary(A, i, n):
    if i == 0:
        return A * n
    return A * (1 - (1+i)**(-n)) / i

def future_value_ordinary(A, i, n):
    if i == 0:
        return A * n
    return A * (((1+i)**n - 1) / i)

def present_value_due(A, i, n):
    return present_value_ordinary(A, i, n) * (1+i)

def future_value_due(A, i, n):
    return future_value_ordinary(A, i, n) * (1+i)
