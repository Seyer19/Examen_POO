<a id="inicio"></a>

![Banner del proyecto POOkedex](docs/img/banner.svg)

# POOkedex: tutorial de Markdown documentando una Pokédex en Python

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-persistencia-003B57?logo=sqlite&logoColor=white)
![POO](https://img.shields.io/badge/Paradigma-POO-8A2BE2)
![UABC](https://img.shields.io/badge/UABC-FCITEC-00723F)

| Dato | Valor |
|:---|:---|
| **Universidad** | Universidad Autónoma de Baja California (UABC), FCITEC |
| **Materia** | Lenguajes de Programación Orientada a Objetos |
| **Profesor** | Emmanuel Gómez |
| **Grupo / Periodo** | 544 / 2026-2 |
| **Integrantes** | Reyes González Arath, Ibarra Cota Pablo Gael |
| **Repositorio** | [github.com/Seyer19/Examen_POO](https://github.com/Seyer19/Examen_POO) |

---

<a id="resumen"></a>

## Resumen

**¿A quién va dirigido?** A estudiantes de Ingeniería en Computación (o cualquier persona que empieza a programar) que necesitan documentar un proyecto en GitHub y quieren aprender la sintaxis de **Markdown** con un caso real, no con ejemplos sueltos.

**¿Cuál es el objetivo?** Que al terminar el tutorial sepas escribir encabezados, párrafos, citas, reglas horizontales, énfasis, listas, código, enlaces, imágenes, tablas y checklists, entre otros elementos, usando como contenido la **Pokédex** del examen de POO: un programa de consola en Python que aplica clases abstractas, herencia múltiple, polimorfismo, persistencia con SQLite, manejo de excepciones y registro de batallas en archivos.

Cada sección del tutorial sigue el mismo formato:

1. Una breve explicación del elemento.
2. **Sintaxis:** el código Markdown crudo, dentro de un bloque de código.
3. **Resultado:** cómo se ve ese mismo código ya renderizado por GitHub.
4. Un enlace para **volver al índice**.

---

<a id="indice"></a>

## Índice de temas

1. [Acerca del proyecto](#acerca)
2. [Encabezados](#encabezados)
3. [Párrafos y saltos de línea](#parrafos)
4. [Citas](#citas)
5. [Líneas divisoras / reglas horizontales](#divisoras)
6. [Énfasis y estilos de texto](#enfasis)
7. [Listas ordenadas y desordenadas](#listas)
8. [Código en línea y bloques de código](#codigo)
9. [Enlaces](#enlaces)
10. [Imágenes](#imagenes)
11. [Tablas](#tablas)
12. [Checklist (lista de tareas)](#checklist)
13. [Diagramas con Mermaid](#mermaid)
14. [Secciones colapsables](#colapsables)
15. [Alertas de GitHub](#alertas)
16. [Notas al pie](#notas-pie)
17. [Escapar caracteres especiales](#escapar)
18. [Cómo ejecutar la Pokédex](#ejecutar)
19. [Capturas del programa](#capturas)
20. [Estructura del repositorio](#estructura)
21. [Referencias](#referencias)

---

<a id="acerca"></a>

## 1. Acerca del proyecto

La **POOkedex** es una Pokédex de consola. El usuario escribe su nombre, elige uno de cuatro Pokémon iniciales y desde un menú numérico puede ver sus detalles, hacerlo hablar, entrenarlo (cuatro tipos de entrenamiento), combatir contra enemigos aleatorios, atraparlos, crear enemigos personalizados, guardar la partida en una base de datos y consultar el historial de batallas.

El proyecto se construyó en dos etapas:

- **Primera parte (unidades 2 y 3):** clases, objetos, clases abstractas con el módulo `abc`, herencia, herencia múltiple, polimorfismo, especialización y menús interactivos con `input()`.
- **Segunda parte:** persistencia con **SQLite**, manejo de excepciones con `try/except` y registro de cada batalla en un archivo `.txt`.

Por indicación del examen, **el código no lleva comentarios**: toda la explicación vive en este README y en las guías de estudio del repositorio.

[Volver al índice](#indice)

---

<a id="encabezados"></a>

## 2. Encabezados

Los encabezados organizan el documento en secciones. Se escriben con el símbolo `#` al inicio de la línea seguido de un espacio. Hay seis niveles: un `#` es el título principal y seis `######` es el nivel más pequeño. GitHub usa los encabezados para generar la tabla de contenido automática del README.

**Sintaxis:**

```markdown
# POOkedex
## Clases del proyecto
### PokemonBase
#### Atributos
##### Metodos abstractos
###### hablar()
```

**Resultado:**

> # POOkedex
> ## Clases del proyecto
> ### PokemonBase
> #### Atributos
> ##### Metodos abstractos
> ###### hablar()

> **Buena práctica:** usa un solo `#` por documento (el título) y no te saltes niveles; después de un `##` va un `###`, no un `####`.

[Volver al índice](#indice)

---

<a id="parrafos"></a>

## 3. Párrafos y saltos de línea

Un párrafo es simplemente texto. Para separar dos párrafos se deja **una línea en blanco** entre ellos. Si solo presionas Enter una vez, Markdown une las líneas en el mismo párrafo. Para forzar un salto de línea sin crear un párrafo nuevo, termina la línea con dos espacios o con la etiqueta `<br>`.

**Sintaxis:**

```markdown
La Pokedex inicia dando la bienvenida al usuario y pidiendo su nombre.
Esta linea se une a la anterior porque no hay linea en blanco.

Este es un segundo parrafo: el usuario elige entre Squirtle, Charmander,
Pichu y Bulbasaur.

Ataque: 55<br>
Defensa: 35<br>
Vida: 90
```

**Resultado:**

La Pokedex inicia dando la bienvenida al usuario y pidiendo su nombre.
Esta linea se une a la anterior porque no hay linea en blanco.

Este es un segundo parrafo: el usuario elige entre Squirtle, Charmander,
Pichu y Bulbasaur.

Ataque: 55<br>
Defensa: 35<br>
Vida: 90

[Volver al índice](#indice)

---

<a id="citas"></a>

## 4. Citas

Las citas (*blockquotes*) resaltan texto que viene de otra fuente, como las instrucciones del examen. Se escriben con `>` al inicio de la línea. Se pueden anidar con `>>` y pueden contener otros elementos de Markdown, como listas o negritas.

**Sintaxis:**

```markdown
> **Regla principal del combate:** el ataque de un Pokemon se resta primero
> contra la defensa del oponente. Cuando la defensa llega a 0, el dano
> restante pasa a restarse a la vida. No debe haber valores negativos.
>
>> Nota del equipo: esto se implemento en el metodo estatico
>> `Combate.aplicar_dano()`.
```

**Resultado:**

> **Regla principal del combate:** el ataque de un Pokemon se resta primero
> contra la defensa del oponente. Cuando la defensa llega a 0, el dano
> restante pasa a restarse a la vida. No debe haber valores negativos.
>
>> Nota del equipo: esto se implemento en el metodo estatico
>> `Combate.aplicar_dano()`.

[Volver al índice](#indice)

---

<a id="divisoras"></a>

## 5. Líneas divisoras / reglas horizontales

Una regla horizontal dibuja una línea que separa visualmente bloques de contenido. Se escribe con tres o más guiones `---`, asteriscos `***` o guiones bajos `___` en una línea sola. Deja una línea en blanco antes, porque `---` justo debajo de un texto lo convierte en encabezado.

**Sintaxis:**

```markdown
Fin del menu principal.

---

Inicio del menu de entrenamiento.

***

Inicio del menu de combate.

___
```

**Resultado:**

Fin del menu principal.

---

Inicio del menu de entrenamiento.

***

Inicio del menu de combate.

___

[Volver al índice](#indice)

---

<a id="enfasis"></a>

## 6. Énfasis y estilos de texto

El énfasis destaca palabras importantes. Markdown estándar ofrece negrita, cursiva y la combinación de ambas; GitHub agrega el tachado, y algunas etiquetas HTML sencillas también funcionan.

| Estilo | Sintaxis | Uso típico en este README |
|:---|:---|:---|
| Negrita | `**texto**` o `__texto__` | Conceptos clave |
| Cursiva | `*texto*` o `_texto_` | Términos en inglés |
| Negrita y cursiva | `***texto***` | Advertencias muy importantes |
| Tachado | `~~texto~~` | Algo que ya cambió |
| Resaltado | `<mark>texto</mark>` | Valores a revisar |
| Tecla | `<kbd>Ctrl</kbd>` | Atajos de teclado |
| Subíndice / superíndice | `H<sub>2</sub>O`, `x<sup>2</sup>` | Fórmulas |

**Sintaxis:**

```markdown
La clase **PokemonBase** es abstracta y usa el modulo *abc*.
El ataque especial multiplica el dano por ***1.5***.
La opcion "Salir" ya no es la 7, ~~ahora es la 8~~, ahora es la **10**.
La probabilidad de atrapar es <mark>0.8</mark>.
Para cerrar el programa en cualquier momento presiona <kbd>Ctrl</kbd> + <kbd>C</kbd>.
Dano especial = ataque x 1.5<sup>*</sup>
```

**Resultado:**

La clase **PokemonBase** es abstracta y usa el modulo *abc*.
El ataque especial multiplica el dano por ***1.5***.
La opcion "Salir" ya no es la 7, ~~ahora es la 8~~, ahora es la **10**.
La probabilidad de atrapar es <mark>0.8</mark>.
Para cerrar el programa en cualquier momento presiona <kbd>Ctrl</kbd> + <kbd>C</kbd>.
Dano especial = ataque x 1.5<sup>*</sup>

[Volver al índice](#indice)

---

<a id="listas"></a>

## 7. Listas ordenadas y desordenadas

### 7.1 Listas desordenadas

Se escriben con `-`, `*` o `+` seguidos de un espacio. Para anidar una lista dentro de otra, deja dos o cuatro espacios de sangría.

**Sintaxis:**

```markdown
- Clases abstractas
  - PokemonBase
  - Entrenamiento
- Clase concreta: Pokemon
- Clase puente (herencia multiple): PokemonConEntrenamiento
- Subclases por tipo
  - PokemonAgua
  - PokemonFuego
  - PokemonElectrico
  - PokemonHierba
  - PokemonDragon
  - PokemonFantasma
```

**Resultado:**

- Clases abstractas
  - PokemonBase
  - Entrenamiento
- Clase concreta: Pokemon
- Clase puente (herencia multiple): PokemonConEntrenamiento
- Subclases por tipo
  - PokemonAgua
  - PokemonFuego
  - PokemonElectrico
  - PokemonHierba
  - PokemonDragon
  - PokemonFantasma

### 7.2 Listas ordenadas

Se escriben con un número seguido de punto. Markdown numera solo: aunque escribas `1.` en todas las líneas, el resultado sale como 1, 2, 3. Puedes combinar listas ordenadas y desordenadas.

**Sintaxis:**

```markdown
Menu principal de la Pokedex:

1. Detalles de mi Pokemon
2. Hablar Pokemon
3. Entrenamiento
   1. Entrenamiento Normal
   2. Entrenamiento Individual
   3. Entrenamiento Intensivo
   4. Entrenamiento Personalizado
4. Combatir
5. Ver Pokemon Atrapados
6. Crear Pokemon Enemigo
7. Guardar partida
8. Pruebas de Manejo de Errores
9. Ver Registro de Batallas
10. Salir
```

**Resultado:**

Menu principal de la Pokedex:

1. Detalles de mi Pokemon
2. Hablar Pokemon
3. Entrenamiento
   1. Entrenamiento Normal
   2. Entrenamiento Individual
   3. Entrenamiento Intensivo
   4. Entrenamiento Personalizado
4. Combatir
5. Ver Pokemon Atrapados
6. Crear Pokemon Enemigo
7. Guardar partida
8. Pruebas de Manejo de Errores
9. Ver Registro de Batallas
10. Salir

[Volver al índice](#indice)

---

<a id="codigo"></a>

## 8. Código en línea y bloques de código

### 8.1 Código en línea

Para mencionar un nombre de clase, método o archivo dentro de un párrafo, enciérralo entre comillas invertidas `` ` ``.

**Sintaxis:**

```markdown
El metodo `entrenar()` suma 10 a `ataque`, `defensa` y `vida`, y 1 a `nivel`.
La partida se guarda en el archivo `pokedex.db`.
```

**Resultado:**

El metodo `entrenar()` suma 10 a `ataque`, `defensa` y `vida`, y 1 a `nivel`.
La partida se guarda en el archivo `pokedex.db`.

### 8.2 Bloques de código con resaltado de sintaxis

Para varias líneas se usan tres comillas invertidas antes y después del bloque. Si después de las comillas de apertura escribes el lenguaje (`python`, `sql`, `bash`, `text`...), GitHub colorea la sintaxis.

**Sintaxis:**

````markdown
```python
from abc import ABC, abstractmethod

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

class PokemonConEntrenamiento(Pokemon, Entrenamiento):
    pass
```
````

**Resultado:**

```python
from abc import ABC, abstractmethod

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

class PokemonConEntrenamiento(Pokemon, Entrenamiento):
    pass
```

> **¿Por qué `PokemonConEntrenamiento` solo tiene `pass`?** Porque `Pokemon` ya implementa `subirAtaque()`, `subirDefensa()` y `subirVida()`. Al heredar de las dos clases, esas implementaciones cumplen el contrato abstracto de `Entrenamiento` sin repetir código. Eso es exactamente lo que pedía el punto 4.2 del examen.

### 8.3 Polimorfismo: el mismo método, distinto comportamiento

Cada subclase sobrescribe `actualizar()` (el **Entrenamiento Intensivo**) con boosts diferentes según su tipo:

```python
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
```

### 8.4 Bloques para salidas de consola y SQL

Usa `text` (o `console`) cuando quieras mostrar la salida del programa sin colores. Esta es una salida real del programa al evolucionar a Pichu y entrar a combate:

````markdown
```text
El pokemon ha evolucionado! Ahora es: Pikachu

Pikachu    Ataque: 55  Defensa: 35  Vida: 90  Nivel: 0  Evolucion: 2
```
````

**Resultado:**

```text
El pokemon ha evolucionado! Ahora es: Pikachu

Pikachu    Ataque: 55  Defensa: 35  Vida: 90  Nivel: 0  Evolucion: 2
```

```text
Un Treecko salvaje aparece!
==================================================
TU POKEMON: Pikachu
  Ataque : 55
  Defensa: 35
  Vida   : 90
ENEMIGO: Treecko
  Ataque : 30
  Defensa: 25
  Vida   : 60
==================================================

1. Pasar turno
2. Ataque normal
3. Ataque especial
4. Huir
Elige una opcion: 3
Pikachu usa Impactrueno y causa 82
Treecko usa ataque normal y causa 30 de danio
```

Y con `sql` se colorea la estructura de la base de datos que crea `persistencia.py`:

```sql
CREATE TABLE IF NOT EXISTS partidas (
    id_partida INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_entrenador TEXT UNIQUE,
    fecha_guardado TEXT
);
```

> **Truco:** para mostrar un bloque de código *dentro* de otro bloque (como en los ejemplos de **Sintaxis** de esta sección), el bloque exterior debe abrir y cerrar con **cuatro** comillas invertidas y el interior con tres.

[Volver al índice](#indice)

---

<a id="enlaces"></a>

## 9. Enlaces

Un enlace se escribe con el texto entre corchetes y la dirección entre paréntesis: `[texto](url)`. Hay varias formas útiles:

| Tipo | Sintaxis | Para qué sirve |
|:---|:---|:---|
| Externo | `[Python](https://www.python.org)` | Ir a otra página |
| Con título | `[Python](https://www.python.org "Sitio oficial")` | Muestra un texto al pasar el mouse |
| Relativo | `[combate.py](combate.py)` | Abrir un archivo del mismo repositorio |
| A una sección | `[Tablas](#tablas)` | Saltar dentro del mismo documento |
| Por referencia | `[docs de sqlite3][sqlite]` | Mantener las URL largas al final |
| Automático | `<https://github.com/Seyer19>` | Mostrar la URL tal cual |

**Sintaxis:**

```markdown
- Lenguaje: [Python](https://www.python.org "Sitio oficial de Python")
- Codigo del combate: [combate.py](combate.py)
- Guia de estudio: [GUIA_PERSISTENCIA.md](GUIA_PERSISTENCIA.md)
- Saltar a la seccion de [Tablas](#tablas)
- Documentacion de [sqlite3][sqlite] y del modulo [abc][abc]
- Perfil del autor: <https://github.com/Seyer19>

[sqlite]: https://docs.python.org/3/library/sqlite3.html
[abc]: https://docs.python.org/3/library/abc.html
```

**Resultado:**

- Lenguaje: [Python](https://www.python.org "Sitio oficial de Python")
- Codigo del combate: [combate.py](combate.py)
- Guia de estudio: [GUIA_PERSISTENCIA.md](GUIA_PERSISTENCIA.md)
- Saltar a la seccion de [Tablas](#tablas)
- Documentacion de [sqlite3][sqlite] y del modulo [abc][abc]
- Perfil del autor: <https://github.com/Seyer19>

[sqlite]: https://docs.python.org/3/library/sqlite3.html
[abc]: https://docs.python.org/3/library/abc.html

### 9.1 Cómo funcionan los marcadores de este README

Todos los enlaces del [índice](#indice) apuntan a un **marcador** colocado justo antes de cada sección con una etiqueta HTML `<a id="..."></a>`. Se usan marcadores explícitos porque los títulos tienen acentos y números, y así el enlace no depende de cómo GitHub convierta el título en identificador.

```markdown
<a id="tablas"></a>

## 11. Tablas

...contenido...

[Volver al indice](#indice)
```

[Volver al índice](#indice)

---

<a id="imagenes"></a>

## 10. Imágenes

Una imagen se escribe igual que un enlace, pero con un signo de exclamación al inicio: `![texto alternativo](ruta)`. El texto alternativo se muestra si la imagen no carga y lo leen los lectores de pantalla, así que debe describir la imagen.

### 10.1 Imagen local del repositorio

**Sintaxis:**

```markdown
![Banner del proyecto POOkedex](docs/img/banner.svg)
```

**Resultado:**

![Banner del proyecto POOkedex](docs/img/banner.svg)

### 10.2 Imágenes externas (insignias o *badges*)

Las insignias de [shields.io](https://shields.io) son imágenes generadas por URL. Se usan mucho al inicio de los README.

**Sintaxis:**

```markdown
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-persistencia-003B57?logo=sqlite&logoColor=white)
```

**Resultado:**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-persistencia-003B57?logo=sqlite&logoColor=white)

### 10.3 Imagen con enlace y con tamaño controlado

Si envuelves una imagen en un enlace, al hacer clic se abre la URL. Para cambiar el tamaño, Markdown no tiene sintaxis propia, así que se usa la etiqueta HTML `<img>`.

**Sintaxis:**

```markdown
[![Ver repositorio](https://img.shields.io/badge/GitHub-Examen__POO-181717?logo=github)](https://github.com/Seyer19/Examen_POO)

<img src="docs/img/banner.svg" alt="Banner reducido" width="420">
```

**Resultado:**

[![Ver repositorio](https://img.shields.io/badge/GitHub-Examen__POO-181717?logo=github)](https://github.com/Seyer19/Examen_POO)

<img src="docs/img/banner.svg" alt="Banner reducido" width="420">

### 10.4 Captura de pantalla del programa

Las capturas se guardan como `.png` dentro del repositorio y se enlazan con una ruta relativa. Todas las capturas de este README son de una ejecución real del programa y están en la sección [Capturas del programa](#capturas).

**Sintaxis:**

```markdown
![Menu principal de la Pokedex en la terminal](docs/img/02_menu_principal.png)
```

**Resultado:**

![Menu principal de la Pokedex en la terminal](docs/img/02_menu_principal.png)

### 10.5 Varias imágenes lado a lado

Para acomodar imágenes en columnas se puede usar una tabla de Markdown con una imagen en cada celda.

**Sintaxis:**

```markdown
| Evolucion | Pokemon atrapados |
|:---:|:---:|
| ![Evolucion](docs/img/04_evolucion.png) | ![Atrapados](docs/img/06_atrapados.png) |
```

**Resultado:**

| Evolucion | Pokemon atrapados |
|:---:|:---:|
| ![Evolucion](docs/img/04_evolucion.png) | ![Atrapados](docs/img/06_atrapados.png) |

[Volver al índice](#indice)

---

<a id="tablas"></a>

## 11. Tablas

Las tablas se construyen con barras verticales `|` para separar columnas y una fila de guiones `---` debajo del encabezado. Los dos puntos en esa fila controlan la alineación:

- `:---` alinea a la izquierda
- `:---:` centra
- `---:` alinea a la derecha

**Sintaxis:**

```markdown
| Inicial | Tipo | Ataque | Defensa | Vida | Evoluciones |
|:---|:---:|---:|---:|---:|:---|
| Squirtle | Agua | 45 | 60 | 110 | Squirtle, Wartortle, Blastoise |
| Charmander | Fuego | 60 | 40 | 100 | Charmander, Charmeleon, Charizard |
| Pichu | Electrico | 55 | 35 | 90 | Pichu, Pikachu, Raichu |
| Bulbasaur | Hierba | 50 | 50 | 120 | Bulbasaur, Ivysaur, Venusaur |
```

**Resultado:**

| Inicial | Tipo | Ataque | Defensa | Vida | Evoluciones |
|:---|:---:|---:|---:|---:|:---|
| Squirtle | Agua | 45 | 60 | 110 | Squirtle, Wartortle, Blastoise |
| Charmander | Fuego | 60 | 40 | 100 | Charmander, Charmeleon, Charizard |
| Pichu | Electrico | 55 | 35 | 90 | Pichu, Pikachu, Raichu |
| Bulbasaur | Hierba | 50 | 50 | 120 | Bulbasaur, Ivysaur, Venusaur |

### 11.1 Más tablas del proyecto

**Especialización por tipo** (ataque especial y boosts que aplica `actualizar()`):

| Subclase | Ataque especial | Boost ataque | Boost defensa | Boost vida |
|:---|:---|:---:|:---:|:---:|
| `PokemonAgua` | Hidrobomba | +10 | +20 | +20 |
| `PokemonFuego` | Lanzallamas | +20 | +10 | +10 |
| `PokemonElectrico` | Impactrueno | +20 | +10 | +10 |
| `PokemonHierba` | Latigo cepa | +10 | +20 | +20 |
| `PokemonDragon` | Tormenta de dragon | +30 | +50 | +30 |
| `PokemonFantasma` | Plasma de fantasma! | +20 | +10 | +30 |

**Enemigos precargados** (dos con atributos altos y dos con atributos bajos, como pide el examen):

| Enemigo | Tipo | Ataque | Defensa | Vida | Nivel | Dificultad |
|:---|:---:|---:|---:|---:|---:|:---:|
| Aegislash | Fantasma | 280 | 320 | 400 | 70 | Alta |
| Salamence | Dragon | 350 | 220 | 450 | 75 | Alta |
| Treecko | Hierba | 30 | 25 | 60 | 5 | Baja |
| Poliwag | Agua | 20 | 30 | 50 | 4 | Baja |

**Los cuatro entrenamientos:**

| Opción | Método | Qué modifica |
|:---:|:---|:---|
| 1 | `entrenar()` | +10 a ataque, defensa y vida; +1 a nivel (puede evolucionar) |
| 2 | `subirAtaque()` / `subirDefensa()` / `subirVida()` | +20 a un solo atributo |
| 3 | `actualizar()` | Ataque, defensa y vida a la vez, con boosts según el tipo |
| 4 | `entrenamientoPersonalizado()` | Los valores que escriba el usuario (incluye nivel) |

**Cálculo de daño paso a paso** (turno real tomado de `batallas/`, ataque especial de Pikachu contra Treecko):

| Paso | Operación | Defensa de Treecko | Vida de Treecko |
|:---:|:---|---:|---:|
| 0 | Estado inicial | 25 | 60 |
| 1 | Daño especial = 55 x 1.5 = **82** | 25 | 60 |
| 2 | 82 > 25, la defensa queda en 0 | 0 | 60 |
| 3 | Sobrante 82 - 25 = 57 pasa a la vida | 0 | 3 |

[Volver al índice](#indice)

---

<a id="checklist"></a>

## 12. Checklist (lista de tareas)

Las listas de tareas son listas desordenadas con `[ ]` (pendiente) o `[x]` (completada). En GitHub se muestran como casillas, y en *issues* y *pull requests* incluso se pueden marcar con un clic.

**Sintaxis:**

```markdown
- [x] Clase abstracta `PokemonBase` con el modulo `abc`
- [x] Metodos abstractos: `hablar()`, `actualizar()`, `detallesPokemon()`, `entrenar()`
- [x] Clase abstracta `Entrenamiento` y herencia multiple en `PokemonConEntrenamiento`
- [x] Subclases Agua, Fuego, Electrico y Hierba con `ataque_especial`
- [ ] Probar todas las evoluciones hasta la evolucion 3
```

**Resultado:**

- [x] Clase abstracta `PokemonBase` con el modulo `abc`
- [x] Metodos abstractos: `hablar()`, `actualizar()`, `detallesPokemon()`, `entrenar()`
- [x] Clase abstracta `Entrenamiento` y herencia multiple en `PokemonConEntrenamiento`
- [x] Subclases Agua, Fuego, Electrico y Hierba con `ataque_especial`
- [ ] Probar todas las evoluciones hasta la evolucion 3

### 12.1 Checklist completo de requisitos del examen

**Primera parte (POO):**

- [x] Clase base abstracta `PokemonBase` con atributos predeterminados
- [x] Evolución al llegar a nivel 100, con reinicio de nivel y límite de 3 evoluciones
- [x] El nombre cambia al evolucionar (Pichu, Pikachu, Raichu)
- [x] Clase concreta `Pokemon` con `subirAtaque()`, `subirDefensa()` y `subirVida()` (+20)
- [x] `actualizar()` sobrescrito en cada subclase (polimorfismo)
- [x] 4 enemigos precargados (2 fuertes, 2 débiles) y opción de crear enemigo personalizado
- [x] Combate por turnos: pasar turno, ataque normal, ataque especial y huir
- [x] El enemigo elige su acción con `random`
- [x] El daño se resta primero a la defensa y el sobrante a la vida, sin negativos
- [x] Atrapar al enemigo derrotado (probabilidad de 0.8) y `verPokemonsAtrapados()`
- [x] Menús numéricos con `input()` y opción de regresar o cancelar en cada uno
- [x] Código sin comentarios

**Segunda parte (extras):**

- [x] Persistencia de partidas con SQLite (`persistencia.py`)
- [x] Manejo de excepciones con `try/except` (`errores.py` y en todo el programa)
- [x] Registro de cada batalla en archivos `.txt` (`registro_batallas.py`)
- [x] Dos tipos adicionales: Dragón y Fantasma

[Volver al índice](#indice)

---

<a id="mermaid"></a>

## 13. Diagramas con Mermaid

GitHub puede dibujar diagramas a partir de texto usando un bloque de código con el lenguaje `mermaid`. Es ideal para representar la jerarquía de clases sin tener que hacer una imagen aparte.

**Sintaxis:**

````markdown
```mermaid
classDiagram
    class PokemonBase {
        <<abstract>>
        +nombre
        +ataque
        +defensa
        +vida
        +nivel
        +evolucion
        +atrapado
        +hablar()*
        +actualizar()*
        +detallesPokemon()*
        +entrenar()*
    }
    class Entrenamiento {
        <<abstract>>
        +subirAtaque()*
        +subirDefensa()*
        +subirVida()*
    }
    class Pokemon {
        +revisarEvolucion()
        +entrenamientoPersonalizado()
    }
    class PokemonConEntrenamiento
    class Entrenador {
        +nombre
        +pokemon
        +atrapados
        +atrapar()
        +verPokemonsAtrapados()
    }
    PokemonBase <|-- Pokemon
    Pokemon <|-- PokemonConEntrenamiento
    Entrenamiento <|-- PokemonConEntrenamiento
    PokemonConEntrenamiento <|-- PokemonAgua
    PokemonConEntrenamiento <|-- PokemonFuego
    PokemonConEntrenamiento <|-- PokemonElectrico
    PokemonConEntrenamiento <|-- PokemonHierba
    PokemonConEntrenamiento <|-- PokemonDragon
    PokemonConEntrenamiento <|-- PokemonFantasma
    Entrenador o-- PokemonConEntrenamiento : atrapados
```
````

**Resultado:**

```mermaid
classDiagram
    class PokemonBase {
        <<abstract>>
        +nombre
        +ataque
        +defensa
        +vida
        +nivel
        +evolucion
        +atrapado
        +hablar()*
        +actualizar()*
        +detallesPokemon()*
        +entrenar()*
    }
    class Entrenamiento {
        <<abstract>>
        +subirAtaque()*
        +subirDefensa()*
        +subirVida()*
    }
    class Pokemon {
        +revisarEvolucion()
        +entrenamientoPersonalizado()
    }
    class PokemonConEntrenamiento
    class Entrenador {
        +nombre
        +pokemon
        +atrapados
        +atrapar()
        +verPokemonsAtrapados()
    }
    PokemonBase <|-- Pokemon
    Pokemon <|-- PokemonConEntrenamiento
    Entrenamiento <|-- PokemonConEntrenamiento
    PokemonConEntrenamiento <|-- PokemonAgua
    PokemonConEntrenamiento <|-- PokemonFuego
    PokemonConEntrenamiento <|-- PokemonElectrico
    PokemonConEntrenamiento <|-- PokemonHierba
    PokemonConEntrenamiento <|-- PokemonDragon
    PokemonConEntrenamiento <|-- PokemonFantasma
    Entrenador o-- PokemonConEntrenamiento : atrapados
```

> El rombo vacío (`o--`) representa **agregación**: el `Entrenador` contiene Pokémon atrapados, pero los Pokémon existen por sí mismos.

[Volver al índice](#indice)

---

<a id="colapsables"></a>

## 14. Secciones colapsables

Con las etiquetas HTML `<details>` y `<summary>` se crea un bloque que el lector puede abrir o cerrar. Sirve para esconder contenido largo, como un archivo de registro completo. Deja una línea en blanco después de `<summary>` para que el Markdown interior se renderice.

**Sintaxis:**

````markdown
<details>
<summary>Ver un archivo de registro de batalla completo</summary>

```text
=== COMBATE ===
Entrenador: Arath
Pokémon: Pikachu
...
```

</details>
````

**Resultado:**

<details>
<summary>Ver un archivo de registro de batalla completo</summary>

```text
=== COMBATE ===
Entrenador: Arath
Pokémon: Pikachu
Detalles: Ataque: 55 | Defensa: 35 | Vida: 90 | Nivel: 0 | Evolucion: 2
Enemigo: Treecko
Detalles Enemigo: Ataque: 30 | Defensa: 25 | Vida: 60 | Nivel: 5 | Evolucion: 1
== TURNO 1 ==
Pikachu usa ataque especial (Impactrueno)
Daño de ataque: 82
Stats de Treecko -> Defensa: 0 | Vida: 3
Treecko usa ataque normal
Pikachu recibe ataque de 30
Stats de Pikachu -> Defensa: 5 | Vida: 90
== TURNO 2 ==
Pikachu usa ataque especial (Impactrueno)
Daño de ataque: 82
Stats de Treecko -> Defensa: 0 | Vida: 0
Resultado: ¡Victoria!, Has derrotado al Pokémon enemigo y lo has atrapado!
Fecha y hora de la batalla: 29-11-2026 22:08
--------------------------
```

</details>

[Volver al índice](#indice)

---

<a id="alertas"></a>

## 15. Alertas de GitHub

GitHub tiene una sintaxis especial de citas que se muestran como cuadros de color: `NOTE`, `TIP`, `IMPORTANT`, `WARNING` y `CAUTION`. Fuera de GitHub se ven como citas normales.

**Sintaxis:**

```markdown
> [!NOTE]
> La partida se guarda automaticamente al crear un entrenador nuevo.

> [!TIP]
> Usa el Entrenamiento Personalizado con nivel 99 para ver una evolucion rapido.

> [!WARNING]
> Si tu Pokemon llega a vida 0 no podras iniciar otro combate hasta entrenarlo.
```

**Resultado:**

> [!NOTE]
> La partida se guarda automaticamente al crear un entrenador nuevo.

> [!TIP]
> Usa el Entrenamiento Personalizado con nivel 99 para ver una evolucion rapido.

> [!WARNING]
> Si tu Pokemon llega a vida 0 no podras iniciar otro combate hasta entrenarlo.

[Volver al índice](#indice)

---

<a id="notas-pie"></a>

## 16. Notas al pie

Las notas al pie agregan aclaraciones sin interrumpir la lectura. Se marca el lugar con `[^nombre]` y en cualquier parte del documento se escribe la nota con `[^nombre]: texto`. GitHub las junta al final de la página con un enlace de regreso.

**Sintaxis:**

```markdown
El ataque especial causa 50% mas de dano[^multiplicador] y el enemigo
derrotado puede escapar de la Pokebola[^probabilidad].

[^multiplicador]: Definido en el atributo de clase `Combate.Multiplicador = 1.5`.
[^probabilidad]: Definido en `Combate.Prob_Atrapar = 0.8`, es decir, 80% de exito.
```

**Resultado:**

El ataque especial causa 50% mas de dano[^multiplicador] y el enemigo
derrotado puede escapar de la Pokebola[^probabilidad].

[^multiplicador]: Definido en el atributo de clase `Combate.Multiplicador = 1.5`.
[^probabilidad]: Definido en `Combate.Prob_Atrapar = 0.8`, es decir, 80% de exito.

[Volver al índice](#indice)

---

<a id="escapar"></a>

## 17. Escapar caracteres especiales

Si quieres que un símbolo de Markdown aparezca tal cual (por ejemplo, un asterisco o un `#` al inicio de línea), escríbelo con una barra invertida `\` antes. Algunos caracteres que se pueden escapar son: `\`, `*`, `_`, `{ }`, `[ ]`, `( )`, `#`, `+`, `-`, `.`, `!` y `|`.

**Sintaxis:**

```markdown
\*Esto no esta en cursiva\*

\# Esto no es un encabezado

El dano especial es ataque \* 1.5

1\. Esto no es una lista numerada
```

**Resultado:**

\*Esto no esta en cursiva\*

\# Esto no es un encabezado

El dano especial es ataque \* 1.5

1\. Esto no es una lista numerada

[Volver al índice](#indice)

---

<a id="ejecutar"></a>

## 18. Cómo ejecutar la Pokédex

### Requisitos

- Python 3.8 o superior (probado con Python 3.13)
- No necesita librerías externas: `abc`, `random`, `sqlite3`, `os` y `datetime` vienen con Python

### Pasos

1. Clona el repositorio:

   ```bash
   git clone https://github.com/Seyer19/Examen_POO.git
   cd Examen_POO
   ```

2. Ejecuta el programa principal:

   ```bash
   python main.py
   ```

   En macOS o Linux puede ser `python3 main.py`.

3. Escribe tu nombre, elige tu Pokémon inicial y navega con los números del menú.

Al ejecutarlo por primera vez verás algo así:

```text
==================================
    BIENVENIDO A LA POKEDEX
==================================

[Aviso] No se encontro el archivo 'pokedex.db'. Se creara uno nuevo.

----PARTIDAS GUARDADAS-----
No hay partidas guardadas

Como te llamas?: Arath

Aun no tienes Pokemon. Elige uno de los 4 iniciales:
1. Squirtle (PokemonAgua)  Ataque 45  Defensa 60  Vida 110
2. Charmander (PokemonFuego)  Ataque 60  Defensa 40  Vida 100
3. Pichu (PokemonElectrico)  Ataque 55  Defensa 35  Vida 90
4. Bulbasaur (PokemonHierba)  Ataque 50  Defensa 50  Vida 120
Elige tu Pokemon: 3

Elegiste a Pichu!
Nombre del pokemon: Pichu
Descripcion: Raton electrico bebe que aun no controla su electricidad
Ataque: 55
Defensa: 35
Vida: 90
Nivel: 1
Evolucion: 1
Pokemon no atrapado

Partida guardada correctamente en la BDD.
```

> [!NOTE]
> El programa crea `pokedex.db` y la carpeta `batallas/` en la carpeta desde donde lo ejecutas. Ambos están en `.gitignore`, así que no se suben al repositorio.

[Volver al índice](#indice)

---

<a id="capturas"></a>

## 19. Capturas del programa

Estas capturas salen de una ejecución real de `python main.py`. Los números en **azul** son lo que escribió el usuario, en **amarillo** están los títulos de cada menú y en **verde** los mensajes de éxito.

### 19.1 Inicio y elección del Pokémon inicial

Al no existir `pokedex.db`, el programa avisa que lo va a crear, pide el nombre del entrenador y muestra los cuatro iniciales. Al elegir, imprime los detalles con `detallesPokemon()` y guarda la partida.

![Inicio de la Pokedex y eleccion de Pichu](docs/img/01_inicio.png)

### 19.2 Menú principal y Hablar Pokémon

La opción 2 llama a `hablar()`, que imprime el nombre del Pokémon como su sonido.

![Menu principal y opcion Hablar Pokemon](docs/img/02_menu_principal.png)

### 19.3 Entrenamientos

Después de cada entrenamiento se muestran los stats y el programa regresa al menú de entrenamiento, no al principal. En la captura: Normal (+10 a ataque, defensa y vida, +1 a nivel), Individual (+20 al ataque) e Intensivo (`actualizar()` de `PokemonElectrico`: +20 ataque, +10 defensa, +10 vida).

![Entrenamiento normal, individual e intensivo](docs/img/03_entrenamiento.png)

### 19.4 Evolución

Con el Entrenamiento Personalizado se suman 99 niveles. Al llegar a 100, `revisarEvolucion()` reinicia el nivel en 0, sube la evolución a 2 y cambia el nombre de Pichu a Pikachu.

![Pichu evoluciona a Pikachu](docs/img/04_evolucion.png)

### 19.5 Combate

El enemigo se elige al azar. El ataque especial de Pikachu (Impactrueno) causa 55 x 1.5 = 82 de daño: los primeros 25 se restan a la defensa de Treecko y los 57 restantes a su vida. Al llegar a vida 0, se lanza la Pokébola y la batalla se guarda en un archivo.

![Combate contra Treecko](docs/img/05_combate.png)

### 19.6 Ver Pokémon atrapados

`verPokemonsAtrapados()` de la clase `Entrenador` recorre la lista `atrapados` y muestra los detalles de cada uno.

![Lista de Pokemon atrapados](docs/img/06_atrapados.png)

### 19.7 Registro de batallas

La opción 9 lista los archivos de la carpeta `batallas/` y muestra el que elijas, turno por turno.

![Registro de batallas leido desde archivo](docs/img/07_registro_batallas.png)

### 19.8 Pruebas de manejo de errores

Cada prueba provoca una excepción a propósito y la atrapa con su `except` correspondiente, sin que el programa se cierre.

![Pruebas de ValueError y ZeroDivisionError](docs/img/08_errores.png)

### 19.9 Cargar una partida guardada

Al volver a ejecutar el programa, lee las partidas de `pokedex.db` y permite cargar una por su ID.

![Carga de una partida desde SQLite](docs/img/09_cargar_partida.png)

[Volver al índice](#indice)

---

<a id="estructura"></a>

## 20. Estructura del repositorio

Un bloque de código sin lenguaje es útil para dibujar árboles de carpetas con caracteres:

```text
Examen_POO/
├── main.py                     Menu principal y menus de entrenamiento
├── pokemon.py                  PokemonBase, Entrenamiento, Pokemon y las 6 subclases
├── pokemones.py                Iniciales, enemigos y creacion de enemigos personalizados
├── entrenador.py               Clase Entrenador (agregacion de Pokemon atrapados)
├── combate.py                  Clase Combate: turnos, dano y atrapado
├── persistencia.py             Guardar y cargar partidas con SQLite
├── registro_batallas.py        Registro de cada batalla en archivos .txt
├── errores.py                  Menu de pruebas de excepciones
├── GUIA_PERSISTENCIA.md        Guia de estudio de SQLite
├── GUIA_ARCHIVOS_BATALLAS.md   Guia de estudio del manejo de archivos
├── GUIA_MANEJO_ERRORES.md      Guia de estudio de try/except
├── docs/
│   └── img/
│       ├── banner.svg          Banner de este README
│       └── 01_inicio.png ...   Capturas de la terminal (9 imagenes)
└── README.md                   Este tutorial
```

Para profundizar en la segunda parte del proyecto, revisa las guías:

- [Persistencia con SQLite](GUIA_PERSISTENCIA.md)
- [Registro de batallas en archivos](GUIA_ARCHIVOS_BATALLAS.md)
- [Manejo de errores](GUIA_MANEJO_ERRORES.md)

[Volver al índice](#indice)

---

<a id="referencias"></a>

## 21. Referencias

- GitHub. (s. f.). *Basic writing and formatting syntax*. GitHub Docs. https://docs.github.com/es/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
- GitHub. (s. f.). *Creating diagrams*. GitHub Docs. https://docs.github.com/es/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams
- Gruber, J. (2004). *Markdown: Syntax*. Daring Fireball. https://daringfireball.net/projects/markdown/syntax
- Python Software Foundation. (s. f.). *abc: Abstract Base Classes*. Python 3 documentation. https://docs.python.org/3/library/abc.html
- Python Software Foundation. (s. f.). *sqlite3: DB-API 2.0 interface for SQLite databases*. Python 3 documentation. https://docs.python.org/3/library/sqlite3.html
- Mermaid. (s. f.). *Class diagrams*. https://mermaid.js.org/syntax/classDiagram.html

---

<p align="center">
  Hecho por <b>Reyes González Arath</b> e <b>Ibarra Cota Pablo Gael</b> · UABC FCITEC · 2026
  <br>
  <a href="#inicio">Volver al inicio</a> · <a href="#indice">Volver al índice</a>
</p>
