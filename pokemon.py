from abc import ABC, abstractmethod

class PokemonBase(ABC):
    def __init__(self):

        self.nombre = "Sin pokemon"
        self.descripcion = "No descripcion"
        self.ataque = 0
        self.defensa = 0
        self.vida = 0
        self.nivel = 0
        self.evolucion = 1
        self.evoluciones = []
        self.atrapado = False

    @abstractmethod
    def hablar(self):
        pass

    @abstractmethod
    def actualizar(self):
        pass

    @abstractmethod
    def detallesPokemon(self):
        pass

    @abstractmethod
    def entrenar(self):
        pass

class Entrenamiento(ABC):
    @abstractmethod
    def subirAtaque(self):
        pass

    @abstractmethod
    def subirDefensa(self):
        pass

    @abstractmethod
    def subirVida(self):
        pass

class Pokemon(PokemonBase):
    def detallesPokemon(self):
        print(f"Nombre del pokemon: {self.nombre}")
        print(f"Descripcion: {self.descripcion}")
        print(f"Ataque: {self.ataque}")
        print(f"Defensa: {self.defensa}")
        print(f"Vida: {self.vida}")
        print(f"Nivel: {self.nivel}")
        print(f"Evolucion: {self.evolucion}")

        if self.atrapado == False:
            print("Pokemon no atrapado")
        else:
            print("Pokemon atrapado")

    def hablar(self):
        print(f"El pokemon esta hablando!: {self.nombre}!! {self.nombre}!!")

    def entrenar(self):
        if self.ataque + 10 >= 1000:
            self.ataque = 1000
            print("El ataque ya esta al maximo!")
        else:
            self.ataque += 10

        if self.defensa + 10 >= 1000:
            self.defensa = 1000
            print("La defensa esta al maximo!")
        else:
            self.defensa += 10

        if self.vida + 10 >= 1000:
            self.vida = 1000
            print("La vida esta al maximo!")
        else:
            self.vida += 10

        if self.evolucion < 3:
            self.nivel += 1
            self.revisarEvolucion()
            

    def revisarEvolucion(self):
        if self.nivel >= 100 and self.evolucion < 3:
            self.nivel = 0
            self.evolucion += 1

            if self.evolucion <= len(self.evoluciones):
                self.nombre = self.evoluciones[self.evolucion - 1]

            print(f"El pokemon ha evolucionado! Ahora es: {self.nombre}")
        elif self.evolucion >= 3 and self.nivel >= 100:
            print("El pokemon no puede evolucionar!")

    def entrenamientoPersonalizado(self, ataque, defensa, vida, nivel):
        if self.ataque + ataque >= 1000:
            self.ataque = 1000
            print("El ataque ya esta al maximo!")
        else:
            self.ataque += ataque

        if self.defensa + defensa >= 1000:
            self.defensa = 1000
            print("La defensa ya esta al maximo!")
        else:
            self.defensa += defensa

        if self.vida + vida >= 1000:
            self.vida = 1000
            print("La vida ya esta al maximo!")
        else:
            self.vida += vida

        self.nivel += nivel

        if self.nivel >= 100:
            self.revisarEvolucion()




    def subirAtaque(self):
        boost_ataque = 20

        if self.ataque + boost_ataque >= 1000:
            self.ataque = 1000
            print("El ataque ya esta al maximo!")
        else:
            self.ataque = self.ataque + boost_ataque

    def subirDefensa(self):
        boost_defensa = 20

        if self.defensa + boost_defensa >= 1000:
             self.defensa = 1000
             print("La defensa esta al maximo!")
        else:
            self.defensa = self.defensa + boost_defensa

    def subirVida(self):
        boost_vida = 20

        if self.vida + boost_vida >= 1000:
            self.vida = 1000
            print("La vida esta al maximo!")
        else:
            self.vida = self.vida + boost_vida

    def actualizar(self):
        boost_ataque = 20
        boost_defensa = 20
        boost_vida = 20

        if self.ataque + boost_ataque > 1000 or self.defensa + boost_defensa > 1000 or self.vida + boost_vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida

class PokemonConEntrenamiento(Pokemon, Entrenamiento):
    pass

class PokemonAgua(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Hidrobomba"

    def actualizar(self):
        boost_ataque = 10
        boost_defensa = 20
        boost_vida = 20

        if self.ataque + boost_ataque > 1000 or self.defensa + boost_defensa > 1000 or self.vida + boost_vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida


class PokemonFuego(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Lanzallamas"

    def actualizar(self):
        boost_ataque = 20
        boost_defensa = 10
        boost_vida = 10

        if self.ataque + boost_ataque > 1000 or self.defensa + boost_defensa > 1000 or self.vida + boost_vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida


class PokemonElectrico(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Impactrueno"

    def actualizar(self):
        boost_ataque = 20
        boost_defensa = 10
        boost_vida = 10

        if self.ataque + boost_ataque > 1000 or self.defensa + boost_defensa > 1000 or self.vida + boost_vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida


class PokemonHierba(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Latigo cepa"

    def actualizar(self):
        boost_ataque = 10
        boost_defensa = 20
        boost_vida = 20

        if self.ataque + boost_ataque > 1000 or self.defensa + boost_defensa > 1000 or self.vida + boost_vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida

class PokemonDragon(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Tormenta de dragon"

    def actualizar(self):
        boost_ataque = 30
        boost_defensa = 50
        boost_vida = 30

        if self.ataque + boost_ataque > 1000 or self.defensa + boost_defensa > 1000 or self.vida + boost_vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida

class PokemonFantasma(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Plasma de fantasma!"

    def actualizar(self):
        boost_ataque = 20
        boost_defensa = 10
        boost_vida = 30

        if self.ataque + boost_ataque > 1000 or self.defensa + boost_defensa > 1000 or self.vida + boost_vida > 1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida

class PokemonDragon(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Tormenta de dragon"

    def actualizar(self):
        boost_ataque = 30
        boost_defensa = 50
        boost_vida = 30

        if self.ataque + boost_ataque >= 1000 or self.defensa + boost_defensa >= 1000 or self.vida + boost_vida >=1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida

class PokemonFantasma(PokemonConEntrenamiento):
    def __init__(self):
        super().__init__()
        self.ataque_especial = "Plasma de fantasma!"

    def actualizar(self):
        boost_ataque = 20
        boost_defensa = 10
        boost_vida = 30

        if self.ataque + boost_ataque >= 1000 or self.defensa + boost_defensa >= 1000 or self.vida + boost_vida >=1000:
            print("Uno o mas de los atributos esta maximizado!")
        else:
            self.ataque = boost_ataque + self.ataque
            self.defensa = boost_defensa + self.defensa
            self.vida = boost_vida + self.vida
