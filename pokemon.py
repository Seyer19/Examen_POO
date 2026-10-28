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
        pass

    @abstractmethod
    def hablar(self):
        pass

    @abstractmethod
    def actualizar(self):
        pass

    @abstractmethod
    def entrenar(self):
        pass

class Pokemon(PokemonBase):
    def detallesPokemon(self):
        print(f"Nombre del pókemon: {self.nombre}")
        print(f"Descripción: {self.descripcion}")
        print(f"Ataque: {self.ataque}")
        print(f"Defensa: {self.defensa}")
        print(f"Vida: {self.vida}")
        print(f"Nivel: {self.nivel}")
        print(f"Evolucion: {self.evolucion}")

        if self.atrapado == False:
            print("Pókemon no atrapado")
        else:
            print("Pókemon atrapado")

    def hablar(self):
        print(f"El pókemon esta hablando!: {self.nombre}!! {self.nombre}!!")

    def entrenar(self):
        if self.ataque > 1000:
            print("El ataque ya esta al maximo!")
        else:
            self.ataque + 10

        if self.defensa > 1000:
            print("La defensa esta al maximo!")
        else:
            self.ataque + 10

        if self.vida > 1000:
            print("La vida esta al maximo!")
        else:
            self.vida + 10

        if self.nivel >= 100:
            print(f"El pókemon ha evolucionado! Ahora es: {self.nombre}")
            self.nivel = 0
            self.evolucion + 1

        elif self.evolucion > 3 and self.nivel >= 100:
            print("El pókemon no puede evolucionar!")

    def subirAtaque(self):
        boost_ataque = 20

        if self.ataque > 1000:
            print("El ataque ya esta al maximo!")
        else:
            self.ataque = self.ataque + boost_ataque

    def subirDefensa(self):
        boost_defensa = 20

        if self.defensa > 1000:
             print("La defensa esta al maximo!")
        else:
            self.defensa = boost_defensa + boost_defensa

    def subirVida(self):
        boost_vida = 20

        if self.vida > 1000:
            print("La vida esta al maximo!")
        else:
            self.vida = self.vida + boost_vida

    def actualizar(self):
        boost_ataque = 20
        boost_defensa = 20
        boost_vida = 20

        if self.ataque or self.defensa or self.vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            boost_ataque = boost_ataque + self.ataque
            boost_defensa = boost_defensa + self.defensa
            boost_vida = boost_vida + self.vida

    
    