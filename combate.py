import random

from errores import leer_texto


class Combate:
    Multiplicador = 1.5
    Prob_Atrapar = 0.8

    def __init__(self, entrenador, enemigos):
        self.entrenador = entrenador
        self.enemigos = enemigos

    @staticmethod
    def aplicar_dano(objetivo, dano):
        if dano <= objetivo.defensa:
            objetivo.defensa -= dano
        else:
            sobrante = dano - objetivo.defensa
            objetivo.defensa = 0
            objetivo.vida = max (0, objetivo.vida - sobrante)

    def atacar(self, atacante, defensor, especial = False):
        if especial:
            dano = int (atacante.ataque  * self.Multiplicador)   
            print(f"{atacante.nombre} usa {atacante.ataque_especial} y causa {dano}") 

        else:
            dano = atacante.ataque
            print(f"{atacante.nombre} usa ataque normal y causa {dano} de danio") 
        self.aplicar_dano(defensor,dano)  


    @staticmethod
    def mostrar_stats(mio, enemigo):
        print("=" * 50)
        for etiqueta, pokemon in (("TU POKEMON", mio), ("ENEMIGO", enemigo)):
            print(f"{etiqueta}: {pokemon.nombre}")
            print(f"  Ataque : {pokemon.ataque}")
            print(f"  Defensa: {pokemon.defensa}")
            print(f"  Vida   : {pokemon.vida}")
        print("=" * 50)
 
    def turno_enemigo(self, enemigo, mio):
        accion = random.choice(["normal", "especial", "pasar"])
        if accion == "pasar":
            print(f" {enemigo.nombre} pasa su turno.")
        else:
            self.atacar(enemigo, mio, accion == "especial")

    def intentar_atrapar(self, original):
        print("Lanzaste una Pokebola...")

        if random.random() < self.Prob_Atrapar:
            self.entrenador.atrapar(original)
            print(f"Atrapaste a {original.nombre}!")
        else:
            print(f"{original.nombre} escapo de la Pokebola y huyo...")

        if original in self.enemigos:
            self.enemigos.remove(original)

 
    def iniciar(self):
        mio = self.entrenador.pokemon

        try:
            # random.choice() lanza IndexError si la lista esta vacia
            enemigo = random.choice(self.enemigos)
        except IndexError:
            print("No hay enemigos disponibles para combatir.")
            print("Crea uno nuevo con la opcion 'Crear Pokemon Enemigo'.")
            return

        vida_mia = mio.vida
        defensa_mia = mio.defensa

        vida_enemigo = enemigo.vida
        defensa_enemigo = enemigo.defensa

        

        print(f"Un {enemigo.nombre} salvaje aparece!")
        while mio.vida > 0 and enemigo.vida > 0:
            self.mostrar_stats(mio,enemigo)

            print("\n1. Pasar turno")
            print("2. Ataque normal")
            print("3. Ataque especial")
            print("4. Huir")

            opcion = leer_texto("Elige una opcion: ")

            if opcion == "1":
                print(f"{mio.nombre} pasa su turno")

            elif opcion == "2":
                self.atacar(mio, enemigo)

            elif opcion == "3":
                self.atacar(mio, enemigo, True)

            elif opcion == "4":
                print("Huiste del combate")
                return

            else:
                print("Opcion invalida. Escribe un numero del 1 al 4.")
                continue

            if enemigo.vida <= 0:
                print(f"\n{enemigo.nombre} ha sido derrotado!")
                self.intentar_atrapar(enemigo)
                break

            self.turno_enemigo(enemigo,mio)

            if mio.vida <=0:
                print(f"\n{mio.nombre} ha sido derrotado!")

                mio.vida = vida_mia
                mio.defensa = defensa_mia

                enemigo.vida = vida_enemigo
                enemigo.defensa = defensa_enemigo
                break