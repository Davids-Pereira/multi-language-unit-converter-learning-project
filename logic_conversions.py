def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
def fahrenheit_to_celsius(f):
    return (f - 32) *5/9
def celsius_to_kelvin(c):
    return c + 273.15
def kelvin_to_celsius(k):
    return k - 273.15
def fahrenheit_to_kelvin(f):
    return (f -32) * 5/9 + 273.15
def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32
def millas_to_km(mi):
    return mi * 1.60934
def km_to_millas(km):
    return km / 1.60934
def libras_a_kilogramos(lbs):
    return lbs * 0.453592
def kilogramos_a_libras(kg):
    return kg / 0.453592

CONVERSIONS = {
    "Celsius a Fahrenheit": celsius_to_fahrenheit,
    "Fahrenheit a Celsius": fahrenheit_to_celsius,
    "Celsius a Kelvin": celsius_to_kelvin,
    "Kelvin a Celsius": kelvin_to_celsius,
    "Fahrenheit a Kelvin": fahrenheit_to_kelvin,
    "Kelvin a Fahrenheit": kelvin_to_fahrenheit,
    "Millas a Kilómetros": millas_to_km,
    "Kilómetros a Millas": km_to_millas,
    "Libras a Kilogramos": libras_a_kilogramos,  
    "Kilogramos a Libras": kilogramos_a_libras,
}