import math

def triangle_wave(x: float) -> float:
    t = math.floor(x/(2*math.pi))
    x = x-2*(t*math.pi)
    if x < math.pi/2:
        return 2*x/math.pi
    if x < math.pi:
        return 2*(1 - x/math.pi)
    if x < 1.5*math.pi:
        return  -2*(x - math.pi)/math.pi
    if x < 2*math.pi:
        return  2*(x - 2*math.pi)/math.pi
    return 2*x

def sawtooth(x: float) -> float:
    t = math.floor(4*x/(math.pi))
    x = 4*x-(t*math.pi)
    if x < math.pi/2:
        return 2*x/math.pi - 1
    if x < math.pi:
        return 2*x/math.pi - 1
    return x

def square_wave(x: float) -> float:
    if x%(2*math.pi) <= math.pi:
        return 1
    return -1

def cascade(x: float) -> float:
    t = (x%math.pi)/math.pi - 1
    i = 1 if x%(2*math.pi) <= math.pi else -1
    return i*math.sqrt(1 - t*t)

def reverse_cascade(x: float) -> float:
    t = (x%math.pi)/math.pi
    i = 1 if x%(2*math.pi) <= math.pi else -1
    return i*math.sqrt(1 - t*t)

def circle_sawtooth(x: float) -> float:
    t = (x%(2*math.pi))/math.pi - 1
    i = 1 if x%(2*math.pi) < math.pi else -1
    return i*math.sqrt(1 - t*t)    

def semicircle_wave(x: float) -> float:
    t = 2*(x%math.pi)/math.pi - 1 
    i = 1 if x%(2*(math.pi)) <= math.pi else -1
    return i*math.sqrt(1 - t*t)

def tooth(x: float) -> float:
    sum = (math.sin(x-math.pi/4)**9 + math.cos(x-math.pi/4)**9)
    return math.cbrt(sum)

def cardio(x: float) -> float:
    x %= math.pi
    exp = math.pow(math.e, -x)*math.sin(10*x)
    return exp

def descending(x: float) -> float:
    x %= 2*math.pi
    if x >= math.pi:
        x = 2*math.pi-x
    exp = math.pow(1.25, -x)*math.cos(3*x)
    return exp


def test(x: float) -> float:
    return 0.3*reverse_cascade(x) + 0.35*math.cos(x) + 0.2*triangle_wave(x) + 0.1*tooth(x) + 0.05*cardio(x)

functions_description = {
            math.sin: "Sin",
            triangle_wave: "Triangle wave",
            sawtooth: "Sawtooth",
            square_wave: "Square wave",
            cascade: "Cascade",
            reverse_cascade: "Reversed cascade",
            circle_sawtooth: "Circle sawtooth",
            semicircle_wave: "Semicircle wave",
            tooth: "Tooth",
            descending: "Descending",
            test: "Test"
        }

functions_list = [math.sin, triangle_wave, sawtooth, square_wave, cascade, reverse_cascade, circle_sawtooth, semicircle_wave, tooth, descending, test]

