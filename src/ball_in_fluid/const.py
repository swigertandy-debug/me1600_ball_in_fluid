from math import pi


class Constants:
    x0 = 0
    v0 = 0
    g = 9.81
    pi = pi
    
    def coefDrag(re: float) -> float:
        if re <= 0:
            raise ValueError("Cd undefined for Re less than 0")
        elif re <= 1:
            return 24/re
        elif re <= 10**3:
            return 18.5 / (re**0.6)
        else:
            return 0.5