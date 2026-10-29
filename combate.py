import random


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
            self.enemigos.remove(original)
            self.entrenador.atrapar(original)
            print(f"Atrapaste a {original.nombre}!")
        else:
            print(f"{original.nombre} escapo de la Pokebola y huyo...")

