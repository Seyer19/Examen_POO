import random
import copy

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