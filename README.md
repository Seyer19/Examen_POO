![Banner del proyecto POOkedex](docs/img/banner.svg)

# POOkedex

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-persistencia-003B57?logo=sqlite&logoColor=white)
![POO](https://img.shields.io/badge/Paradigma-POO-8A2BE2)
![UABC](https://img.shields.io/badge/UABC-FCITEC-00723F)

Pokédex de consola escrita en Python. Eliges un Pokémon inicial, lo entrenas, peleas contra Pokémon salvajes y tratas de atraparlos. Las partidas se guardan en una base de datos SQLite y cada combate queda registrado en un archivo de texto.

| | |
|:---|:---|
| **Universidad** | Universidad Autónoma de Baja California (UABC), FCITEC |
| **Materia** | Lenguajes de Programación Orientada a Objetos |
| **Profesor** | Emmanuel Gómez |
| **Grupo / Periodo** | 544 / 2026-2 |
| **Integrantes** | Reyes González Arath, Ibarra Cota Pablo Gael |

---

## Características

- **4 Pokémon iniciales**: Squirtle (Agua), Charmander (Fuego), Pichu (Eléctrico) y Bulbasaur (Hierba), cada uno con su línea evolutiva.
- **Entrenamiento**: normal, individual (ataque, defensa o vida), intensivo y personalizado. Los stats llegan como máximo a 1000 y el Pokémon evoluciona al alcanzar el nivel 100 (hasta 3 etapas).
- **Combates por turnos**: ataque normal, ataque especial (×1.5 de daño), pasar turno o huir. El daño baja primero la defensa y luego la vida.
- **Atrapar Pokémon**: al ganar un combate se lanza una Pokébola (80 % de probabilidad de éxito).
- **Enemigos personalizados**: crea tus propios enemigos de cualquiera de los 6 tipos.
- **Persistencia con SQLite**: guarda y carga partidas (entrenador, Pokémon actual y atrapados) en `pokedex.db`.
- **Registro de batallas**: cada combate se guarda en `batallas/batalla_<fecha>.txt` y se puede consultar desde el menú.
- **Manejo de errores**: las entradas inválidas no cierran el programa. Además, un menú de pruebas provoca y atrapa `ValueError`, `IndexError`, `ZeroDivisionError`, `FileNotFoundError` e `IOError`.

## Requisitos

- Python 3.8 o superior
- Sin librerías externas: `abc`, `random`, `sqlite3`, `os` y `datetime` vienen con Python

## Cómo ejecutarlo

```bash
git clone https://github.com/Seyer19/Examen_POO.git
cd Examen_POO
python3 main.py
```

Si ya existe una partida guardada puedes cargarla por su ID; si no, el programa pide tu nombre y te deja elegir un Pokémon inicial.

## Menú principal

| Opción | Acción |
|:---:|:---|
| 1 | Detalles de mi Pokémon |
| 2 | Hablar Pokémon |
| 3 | Entrenamiento |
| 4 | Combatir |
| 5 | Ver Pokémon atrapados |
| 6 | Crear Pokémon enemigo |
| 7 | Guardar partida |
| 8 | Pruebas de manejo de errores |
| 9 | Ver registro de batallas |
| 10 | Salir |

## Capturas

| Inicio | Combate |
|:---:|:---:|
| ![Inicio y elección del Pokémon inicial](docs/img/01_inicio.png) | ![Combate contra Treecko](docs/img/05_combate.png) |
| **Evolución** | **Registro de batallas** |
| ![Pichu evoluciona a Pikachu](docs/img/04_evolucion.png) | ![Registro de batallas leído desde archivo](docs/img/07_registro_batallas.png) |

Todas las capturas, explicadas una por una, están en el [tutorial de Markdown](docs/guias/TUTORIAL_MARKDOWN.md#capturas).

## Conceptos de POO aplicados

- **Abstracción**: `PokemonBase` y `Entrenamiento` son clases abstractas (`ABC`) con métodos `@abstractmethod`.
- **Herencia**: `Pokemon` → `PokemonConEntrenamiento` → `PokemonAgua`, `PokemonFuego`, `PokemonElectrico`, `PokemonHierba`, `PokemonDragon` y `PokemonFantasma`.
- **Herencia múltiple**: `PokemonConEntrenamiento` hereda de `Pokemon` y de `Entrenamiento`.
- **Polimorfismo**: cada tipo redefine `actualizar()` y tiene su propio ataque especial (Hidrobomba, Lanzallamas, Impactrueno, Látigo cepa, Tormenta de dragón y Plasma de fantasma).
- **Agregación y composición**: un `Entrenador` tiene su Pokémon actual y una lista de atrapados; un `Combate` usa un `RegistroBatalla`.
- **Métodos estáticos**: `Combate.aplicar_dano()` y `Combate.mostrar_stats()`.

## Estructura del proyecto

```text
Examen_POO/
├── main.py               Menú principal y menús de entrenamiento
├── pokemon.py            Clases abstractas, Pokemon y las 6 subclases por tipo
├── pokemones.py          Iniciales, enemigos y enemigos personalizados
├── entrenador.py         Clase Entrenador
├── combate.py            Turnos, daño y captura
├── persistencia.py       Guardar y cargar partidas con SQLite
├── registro_batallas.py  Escritura y lectura de los registros .txt
├── errores.py            Menú de pruebas de excepciones
└── docs/
    ├── img/              Banner y capturas de la terminal
    └── guias/            Guías de estudio y tutorial de Markdown
```

`pokedex.db` y la carpeta `batallas/` se crean al jugar y están en `.gitignore`.

Por indicación del examen el código no lleva comentarios. Las explicaciones están en las guías.

## Guías de estudio

- [Tutorial de Markdown documentando la Pokédex](docs/guias/TUTORIAL_MARKDOWN.md)
- [Persistencia con SQLite](docs/guias/GUIA_PERSISTENCIA.md)
- [Manejo de errores y excepciones](docs/guias/GUIA_MANEJO_ERRORES.md)
- [Lectura y escritura de archivos (registro de batallas)](docs/guias/GUIA_ARCHIVOS_BATALLAS.md)
- [Notas iniciales del proyecto](docs/guias/README_ANTERIOR.md)
