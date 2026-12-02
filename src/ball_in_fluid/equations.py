from math import pi
from ball_in_fluid.const import Constants


#calculations
def reynolds_number(v: float, rho_liquid: float, diameter: float, viscosity: float) -> float:
    return rho_liquid * abs(v) * diameter / viscosity    #Reynold's Number Equation


def ball_mass(rhoBall: float, diameter: float) -> float:
    return rhoBall*1/6*pi*diameter**3                    # mass = density * sphere volume


def net_force(velocity: float, rhoLiquid: float, rhoBall: float, diameter: float, viscosity: float) -> float:
    # positive is up, same as the assignment
    cD = Constants.coefDrag(reynolds_number(velocity, rhoLiquid, diameter, viscosity))
    buoyancy = rhoLiquid*(1/6)*pi*diameter**3*Constants.g
    weight = ball_mass(rhoBall, diameter)*Constants.g
    # velocity*abs(velocity) keeps drag opposing motion whether the ball rises or sinks
    drag = pi/8*rhoLiquid*velocity*abs(velocity)*cD*diameter**2
    return buoyancy - drag - weight


def accel(velocity: float, rhoLiquid: float, rhoBall: float, diameter: float, viscosity: float) -> float:
    return net_force(velocity, rhoLiquid, rhoBall, diameter, viscosity)/ball_mass(rhoBall, diameter)