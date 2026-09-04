# SISTEMA DE RESERVAS DE HOTEL
# Herencia + Pila + Validaciones



# CLASE PADRE

class Reserva:

    def __init__(self, numero, cliente):
        self.numero = numero
        self.cliente = cliente

    def mostrar_reserva(self):
        print("Numero de reserva:", self.numero)
        print("Cliente:", self.cliente)



# CLASE HIJA

class ReservaHabitacion(Reserva):

    def __init__(self, numero, cliente, habitacion, noches):
        super().__init__(numero, cliente)
        self.habitacion = habitacion
        self.noches = noches

    def mostrar_reserva(self):
        super().mostrar_reserva()
        print("Tipo: Habitacion")
        print("Habitacion:", self.habitacion)
        print("Noches:", self.noches)



# CLASE HIJA


class ReservaSuite(Reserva):

    def __init__(self, numero, cliente, habitacion, noches):
        super().__init__(numero, cliente)
        self.habitacion = habitacion
        self.noches = noches

    def mostrar_reserva(self):
        super().mostrar_reserva()
        print("Tipo: Suite")
        print("Habitacion:", self.habitacion)
        print("Noches:", self.noches)



# CREAR LA PILA

pila = []


# MENU PRINCIPAL

while True:

    print("\n=== SISTEMA DE RESERVAS DE HOTEL ===")
    print("1. Registrar reserva")
    print("2. Atender reserva")
    print("3. Mostrar reservas")
    print("4. Verificar si la pila esta vacia")
    print("5. Salir")

    opcion = input("Seleccione una opcion: ")


    
    # VALIDAR OPCION
    
    if opcion not in ["1", "2", "3", "4", "5"]:
        print("Error: seleccione una opcion del 1 al 5.")
        continue


    
    # 1. REGISTRAR RESERVA

    if opcion == "1":

        while True:

            print("\n=== REGISTRAR RESERVA ===")


            # VALIDAR NUMERO DE RESERVA

            while True:

                numero = input("Ingrese el numero de reserva: ")

                if numero == "":
                    print("Error: el numero no puede estar vacio.")

                elif not numero.isdigit():
                    print("Error: el numero debe contener solamente numeros.")

                else:
                    break


            # VALIDAR CLIENTE

            while True:

                cliente = input("Ingrese el nombre del cliente: ")

                if cliente == "":
                    print("Error: el cliente no puede estar vacio.")

                elif not cliente.replace(" ", "").isalpha():
                    print("Error: el nombre debe contener solamente letras.")

                else:
                    break


            # SELECCIONAR TIPO DE RESERVA

            while True:

                print("\nTipo de habitacion:")
                print("1. Habitacion")
                print("2. Suite")

                tipo = input("Seleccione el tipo: ")

                if tipo == "1" or tipo == "2":
                    break

                else:
                    print("Error: seleccione 1 o 2.")


            # VALIDAR NOMBRE DE HABITACION

            while True:

                habitacion = input("Ingrese el nombre de la habitacion: ")

                if habitacion == "":
                    print("Error: la habitacion no puede estar vacia.")

                else:
                    break


            # VALIDAR CANTIDAD DE NOCHES

            while True:

                noches = input("Ingrese la cantidad de noches: ")

                if noches == "":
                    print("Error: la cantidad de noches no puede estar vacia.")

                elif not noches.isdigit():
                    print("Error: las noches deben ser un numero.")

                elif int(noches) <= 0:
                    print("Error: debe ingresar al menos 1 noche.")

                else:
                    noches = int(noches)
                    break


            # CREAR RESERVA DE HABITACION

            if tipo == "1":

                reserva = ReservaHabitacion(
                    numero,
                    cliente,
                    habitacion,
                    noches
                )


            # CREAR RESERVA DE SUITE

            else:

                reserva = ReservaSuite(
                    numero,
                    cliente,
                    habitacion,
                    noches
                )


            # AGREGAR RESERVA A LA PILA

            pila.append(reserva)

            print("\nReserva registrada correctamente!")
            print("Cantidad de reservas en la pila:", len(pila))


            # PREGUNTAR SI DESEA CONTINUAR

            while True:

                continuar = input(
                    "Desea registrar otra reserva? (s/n): "
                ).lower()

                if continuar == "s" or continuar == "n":
                    break

                else:
                    print("Error: escriba solamente s o n.")


            if continuar == "n":
                break


    # ==========================================
    # 2. ATENDER RESERVA
    # ==========================================

    elif opcion == "2":

        if len(pila) == 0:

            print("\nLa pila esta vacia.")
            print("No hay reservas para atender.")

        else:

            # SACAR LA ULTIMA RESERVA

            reserva = pila.pop()

            print("\n===== RESERVA ATENDIDA =====")

            reserva.mostrar_reserva()

            print("\nReservas restantes:", len(pila))


    # ==========================================
    # 3. MOSTRAR RESERVA
    # ==========================================

    elif opcion == "3":

        if len(pila) == 0:

            print("\nLa pila esta vacia.")
            print("No hay reservas registradas.")

        else:

            print("\n===== RESERVAS EN LA PILA =====")

            # MOSTRAR DE LA ULTIMA A LA PRIMERA

            for reserva in reversed(pila):

                reserva.mostrar_reserva()

                print("")


    # ==========================================
    # 4. VERIFICAR PILA
    # ==========================================

    elif opcion == "4":

        if len(pila) == 0:

            print("\nLa pila esta VACIA.")

        else:

            print("\nLa pila NO esta vacia.")
            print("Cantidad de reservas:", len(pila))


    # ==========================================
    # 5. SALIR
    # ==========================================

    elif opcion == "5":

        print("\nPrograma finalizado.")

        break