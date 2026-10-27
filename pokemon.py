from abc import ABC, abstractmethod

class PokemonBase(ABC):

    STAT_MAX = 1000
    NIVEL_MAX = 100
    EVOLUCION_MAX = 3

    def __init__(self, nombres_evolucion = ("Sin Pokemon", ), descripcion = "No descripcion", ataque = 0
                 , defensa = 0, vida = 0, nivel = 1 , evolucion = 1, atrapado = False):
        
        self.nombres_evolucion = nombres_evolucion
        self.descripcion = descripcion
        self.ataque = ataque
        self.defensa = defensa
        self.vida = vida
        self.nivel = nivel
        self.evolucion = evolucion
        self.evolucion_max = min (len (self.nombres_evolucion), self.EVOLUCION_MAX)
        self.nombre = self.nombres_evolucion[evolucion -1]
        self.atrapado = atrapado
        

    def revisar_evolucion(self):
        if self.nivel >= self.evolucion_max:
            self.nivel = 0
            if self.evolucion < self.evolucion_max:
                self.evolucion += 1
                self.nombre = self.nombres_evolucion[self.evolucion - 1]
                print(f"Tu pokemon ha evolucionado! a {self.nombre}")

    @abstractmethod
    def detallesPokemon(self):
        print(f"Nombre del pokemon: {self.nombre}, Nivel: {self.nivel}")
        print(f"Descripcion: {self.descripcion}")
        print(f"Ataque: {self.ataque}, defensa: {self.defensa}")
        print(f"Vida: {self.vida}, Evolucion: {self.evolucion}")
        print(f"Atrapado? {self.atrapado}")

    @abstractmethod
    def hablar(self):
        print(f"El pokemon {self.nombre}, esta hablando! {self.nombre}! {self.nombre}")

    @abstractmethod
    def actualizar(self):
        pass

    @abstractmethod
    def entrenar(self):
        pass


    
    