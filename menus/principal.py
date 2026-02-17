import RESUELTOS.ejercicio1 as fn1
import RESUELTOS.ejercicio2 as fn2
import EJERCICIOS.ejercicio3 as fn3
def menuPrincipal():
    
    while True:
        print(":: Menú ::")
        print("1. ejercicio 1")
        print("2. ejercicio 2")
        print("3. ejercicio 3")
        print("5.Salir")
        op = int(input("ingrese la opcion: "))
        match (op): 
            case 1: 
                fn1.ejercicio_1()
                print()
            case 2: 
                fn2.ejercicio_2()
                print()
            case 3: 
                fn3.ejercicio_3()
                print()
            case 4: 
                print("Hasta pronto")
                break
            case _:
                print("Opción invalida, ingrese un valor correcto..")
                print()
    