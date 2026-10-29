def menu():
    def menu():
    pokemones = []
    opcion = 0
    while opcion != 5:
        print("\n")
        print("1. Crear Auto")
        print("2. Crear Bicicleta")
        print("3. Crear Avion")
        print("4. Probar vehiculos")
        print("5. Salir")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            marca = input("Marca: ")
            modelo = input("Modelo: ")
            vehiculos.append(Auto(marca, modelo))
            print("Auto creado.")

        elif opcion == "2":
            marca = input("Marca: ")
            tipo = input("Tipo: ")
            vehiculos.append(Bicicleta(marca, tipo))
            print("Bicicleta creada.")

        elif opcion == "3":
            marca = input("Marca: ")
            vuelos = int(input("Numero de vuelos: "))
            capacidad = int(input("Capacidad: "))
            vehiculos.append(Avion(marca, vuelos, capacidad))
            print("Avion creado.")

        elif opcion == "4":
            for v in vehiculos:
                print(f"\n\n")
                v.encender()
                v.acelerar()
                v.avanzar()
                v.detener()
                v.apagar()

        elif opcion == "5":
            print("Adios.")
            break          

        else:
            print("Opcion no valida.")


menu()

