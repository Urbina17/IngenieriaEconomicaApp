try:
    import numpy as _np
    def irr(cashflows):
        try:
            return _np.irr(cashflows)
        except Exception:
            # fallback to manual newton method
            return _irr_newton(cashflows)

    def npv(cashflows, rate):
        arr = _np.array(cashflows)
        periods = _np.arange(len(arr))
        return (_np.sum(arr / ((1+rate)**periods)))
except Exception:
    # minimal fallback implementations
    def _irr_newton(cashflows, guess=0.1, maxiter=100, tol=1e-6):
        rate = guess
        for _ in range(maxiter):
            f = 0.0
            df = 0.0
            for t, cf in enumerate(cashflows):
                f += cf / ((1+rate)**t)
                if t>0:
                    df += -t * cf / ((1+rate)**(t+1))
            if abs(f) < tol:
                return rate
            rate -= f/df if df!=0 else 1e-6
        return rate

    def irr(cashflows):
        return _irr_newton(cashflows)

    def npv(cashflows, rate):
        s = 0.0
        for t, cf in enumerate(cashflows):
            s += cf / ((1+rate)**t)
        return s
