def pedir_datos():
    peso = float(input("Ingrese su peso en kg: "))
    estatura = float(input("Ingrese su estatura en metros: "))
    return peso, estatura


def calcular_imc(peso, estatura):
    imc = peso / (estatura ** 2)
    return imc


def interpretar_imc(imc):
    if imc < 18.5:
        nivel = "Bajo peso"
    elif 18.5 <= imc <= 24.9:
        nivel = "Normal"
    elif 25.0 <= imc <= 29.9:
        nivel = "Sobrepeso"
    else:
        nivel = "Obesidad"
    return nivel


def mostrarR(imc, nivel):
    print(f"Tu índice de masa corporal es {round(imc, 2)}")
    print(f"Nivel de peso: {nivel}")


def ejercicio_3():
    peso, estatura = pedir_datos()
    imc = calcular_imc(peso, estatura)
    nivel = interpretar_imc(imc)
    mostrarR(imc, nivel)


ejercicio_3()
