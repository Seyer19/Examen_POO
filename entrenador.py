class Entrenador:
    def __init__(self, nombre, pokemon = None):
        self.nombre = nombre
        self.pokemon = pokemon
        self.atrapados = []

    def atrapar(self, pokemon):
        pokemon.atrapado = True
        self.atrapados.append(pokemon)

    def verPokemonsAtrapados(self):
        print("-" * 50)
        print(f"  POKEMON ATRAPADOS POR {self.nombre.upper()}")
        print("-" * 50)

        if not self.atrapados:
            print("  Aun no has atrapado ningun Pokemon.")
            return
        
        for indice, pokemon in enumerate(self.atrapados, 1):
            print(f"\n--- #{indice} ---")
            pokemon.detallesPokemon()
        print(f"\nTotal atrapados: {len(self.atrapados)}")