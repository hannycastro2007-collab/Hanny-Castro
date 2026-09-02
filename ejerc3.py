
class Pila:

    def __init__(self):
        self.pila = []

    def agregar(self):
        departamento = input("Ingrese el nombre del departamento: ")
        self.pila.append(departamento)
        print("Departamento agregado correctamente.")

    def remover(self):
        if len(self.pila) == 0:
            print("La pila esta vacia.")
        else:
            departamento = self.pila.pop()
            print("Departamento removido:", departamento)

    def imprimir(self):
        if len(self.pila) == 0:
            print("La pila esta vacia.")
        else:
            print("Departamentos en la pila:")
            for departamento in reversed(self.pila):
                print(departamento)

    def menu(self):
        while True:
            print("* MENU DE OPCIONES *")
            print("1. Agregar departamento")
            print("2. Remover departamento")
            print("3. Imprimir departamentos")
            print("4. Salir")

            opcion = int(input("Seleccione una opcion: "))

            if opcion == 1:
                self.agregar()

            elif opcion == 2:
                self.remover()

            elif opcion == 3:
                self.imprimir()

            elif opcion == 4:
                print("Saliendo del sistema...")
                break

            else:
                print("Opcion no valida.")


pila = Pila()
pila.menu()