def arithmetic_gradient_present(G, i, n):
    # PV of arithmetic gradient G starting at period 2..n (first term 0)
    # PV = G * [ ( (1+i)^n - i*n -1) / (i^2 * (1+i)^n) ]
    if i == 0:
        # sum of arithmetic gradient: G*(n*(n-1)/2) discounted with i=0 -> same sum
        return G * (n*(n-1)/2)
    num = (1+i)**n - i*n - 1
    den = (i**2) * (1+i)**n
    return G * (num/den)

def geometric_gradient_present(g, i, n):
    # For geometric gradient with factor (1+g) per period starting period 1..n
    # PV = sum_{k=1..n} A1 * (1+g)^{k-1} / (1+i)^k
    A1 = g
    pv = 0
    for k in range(1, n+1):
        pv += A1 * ((1+g)**(k-1)) / ((1+i)**k)
    return pv
