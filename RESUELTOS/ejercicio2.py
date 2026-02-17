def pedir_datos():
    cantidad = int(input("Escriba una distancia en centímetros: "))
    return cantidad


def calcular_conversion(cantidad):
    km = cantidad // 100000
    resto = cantidad % 100000
    mts = resto // 100
    resto = resto % 100
    cms = resto
    return km, mts, cms


def mostrarR(cantidad, km, mts, cms):
    print(f"{cantidad} centímetros son {km} km {mts} m {cms} cm.")


def ejercicio_2():
    print("CONVERTIDOR DE CM A KM, M Y CM")
    cantidad = pedir_datos()

    if cantidad <= 0:
        print("Escriba una distancia mayor que cero.")
    else:
        km, mts, cms = calcular_conversion(cantidad)
        mostrarR(cantidad, km, mts, cms)


ejercicio_2()
