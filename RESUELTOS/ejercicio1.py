def pedir_datos():
    numero1 = float(input("Escriba un número: "))
    numero2 = float(input("Escriba otro número: "))
    return numero1, numero2


def comparar_numeros(numero1, numero2):
    if numero1 == numero2:
        return "iguales", numero1, numero2
    elif numero1 > numero2:
        return "diferentes", numero1, numero2  # mayor, menor
    else:
        return "diferentes", numero2, numero1  # mayor, menor


def mostrarR(resultado, mayor, menor):
    if resultado == "iguales":
        print("Los dos números son iguales")
    else:
        print(f"Mayor: {mayor}; Menor: {menor}")


def ejercicio_1():
    numero1, numero2 = pedir_datos()
    resultado, mayor, menor = comparar_numeros(numero1, numero2)
    mostrarR(resultado, mayor, menor)



ejercicio_1()
