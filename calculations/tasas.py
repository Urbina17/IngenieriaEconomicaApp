def nominal_to_effective(r_nominal, m):
    # r_nominal expressed as decimal (e.g., 0.12)
    # nominal rate usually given as r_nominal, convertible m times per year -> periodic r = r_nominal/m
    # effective annual rate = (1 + r_nominal/m)^m - 1
    return (1 + r_nominal/m)**m - 1

def effective_to_nominal(r_effective, m):
    # solve for nominal: r_nominal = m * ((1 + r_eff)^(1/m) - 1)
    return m * ((1 + r_effective)**(1/m) - 1)
