
from pokemones import crear_enemigos, crear_enemigo_personalizado
from persistencia import iniciar_partida, guardar_partida
from combate import Combate
from errores import menu_pruebas_errores
from registro_batallas import menu_registro_batallas


def mostrar_stats(pokemon):
    print(f"\n{pokemon.nombre}    Ataque: {pokemon.ataque}  Defensa: {pokemon.defensa}  "
          f"Vida: {pokemon.vida}  Nivel: {pokemon.nivel}  Evolucion: {pokemon.evolucion}")


def menu_individual(pokemon):
    while True:
        print("\n--- Entrenamiento Individual ---")
        print("1. Subir ataque")
        print("2. Subir defensa")
        print("3. Subir vida")
        print("0. Regresar")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            pokemon.subirAtaque()
        elif opcion == "2":
            pokemon.subirDefensa()
        elif opcion == "3":
            pokemon.subirVida()
        elif opcion == "0":
            return
        else:
            print("Opcion invalida. Escribe un numero del 0 al 3.")
            continue

        mostrar_stats(pokemon)


def entrenamiento_personalizado(pokemon):
    print("\n--- ENTRENAMIENTO PERSONALIZADO ---")

    try:
        ataque = int(input("Aumento de ataque: "))
        defensa = int(input("Aumento de defensa: "))
        vida = int(input("Aumento de vida: "))
        nivel = int(input("Aumento de nivel: "))
    except ValueError:
        print("Error: debes escribir numeros enteros. Entrenamiento cancelado.")
        return

    pokemon.entrenamientoPersonalizado(ataque, defensa, vida, nivel)


def menu_entrenamiento(pokemon):
    while True:
        print("\n========== ENTRENAMIENTO ==========")
        print("1. Entrenamiento Normal")
        print("2. Entrenamiento Individual")
        print("3. Entrenamiento Intensivo")
        print("4. Entrenamiento Personalizado")
        print("0. Regresar al menu principal")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            pokemon.entrenar()
        elif opcion == "2":
            menu_individual(pokemon)
            continue
        elif opcion == "3":
            pokemon.actualizar()
        elif opcion == "4":
            entrenamiento_personalizado(pokemon)
        elif opcion == "0":
            return
        else:
            print("Opcion invalida. Escribe un numero del 0 al 4.")
            continue

        mostrar_stats(pokemon)


def main():
    print("==================================")
    print("    BIENVENIDO A LA POKEDEX")
    print("==================================")

    entrenador = iniciar_partida()

    if entrenador is None:
        print("No se pudo iniciar la partida.")
        return

    nombre = entrenador.nombre
    mi_pokemon = entrenador.pokemon
    enemigos = crear_enemigos()

    print(f"\nHola {nombre}!")

    while True:
        print("\n========== MENU PRINCIPAL ==========")
        print("1. Detalles de mi Pokemon")
        print("2. Hablar Pokemon")
        print("3. Entrenamiento")
        print("4. Combatir")
        print("5. Ver Pokemon Atrapados")
        print("6. Crear Pokemon Enemigo")
        print("7. Guardar partida")
        print("8. Pruebas de Manejo de Errores")
        print("9. Ver Registro de Batallas")
        print("10. Salir")
        opcion = input("Elige una opcion: ")

        try:
            if opcion == "1":
                mi_pokemon.detallesPokemon()
            elif opcion == "2":
                mi_pokemon.hablar()
            elif opcion == "3":
                menu_entrenamiento(mi_pokemon)
            elif opcion == "4":
                Combate(entrenador, enemigos).iniciar()
            elif opcion == "5":
                entrenador.verPokemonsAtrapados()
            elif opcion == "6":
                crear_enemigo_personalizado(enemigos)
            elif opcion == "7":
                guardar_partida(entrenador)
            elif opcion == "8":
                menu_pruebas_errores()
            elif opcion == "9":
                menu_registro_batallas()
            elif opcion == "10":
                print(f"Hasta luego, {nombre}!")
                break
            else:
                print("Opcion invalida. Escribe un numero del 1 al 10.")

        except Exception as error:
            print(f"\n[Error inesperado] {type(error).__name__}: {error}")
            print("No te preocupes, regresaste al menu principal y tu partida sigue activa.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma terminado.")
