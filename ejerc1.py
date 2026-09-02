
pila = []


def agregar_numeros():
    cantidad = int(input("¿Cuantos numeros desea agregar?: "))

    for i in range(cantidad):
        numero = int(input("Ingrese un numero entero: "))
        pila.append(numero)

    print("Numeros agregados correctamente.")


def contar_elementos():
    print("Cantidad de elementos:", len(pila))


def mostrar_elementos():
    if len(pila) == 0:
        print("La pila esta vacia.")
    else:
        print("Elementos de la pila:")
        for numero in pila:
            print(numero)


def promedio():
    if len(pila) == 0:
        print("No hay numeros para calcular el promedio.")
    else:
        suma = sum(pila)
        resultado = suma / len(pila)
        print("El promedio es:", resultado)


while True:
    print(" MENU DE OPCIONES *")
    print("1. Agregar numeros")
    print("2. Contar elementos")
    print("3. Mostrar todos los elementos")
    print("4. Promedio de todos los numeros")
    print("5. Salir del sistema")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        agregar_numeros()
    elif opcion == 2:
        contar_elementos()
    elif opcion == 3:
        mostrar_elementos()
    elif opcion == 4:
        promedio()
    elif opcion == 5:
        print("Saliendo del sistema...")
        break
    else:
        print("Opcion no valida.")