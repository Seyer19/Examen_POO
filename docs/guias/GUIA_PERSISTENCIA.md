# Guía de estudio: Persistencia con SQLite en la Pokédex

Esta guía explica **qué se agregó**, **cómo funciona** y **por qué** está escrito así el módulo [persistencia.py](../../persistencia.py), además de los cambios en [main.py](../../main.py).

---

## 1. ¿Qué es "persistencia"?

Sin persistencia, todo lo que existe en el programa (el entrenador, su Pokémon, los atrapados) vive en la **memoria RAM**. Al cerrar el programa, se pierde.

**Persistir** = guardar el estado en algo que sobrevive al cierre del programa. Aquí se usa una **base de datos SQLite**, que es simplemente un archivo: `pokedex.db`, creado en la carpeta desde donde ejecutas el programa.

La idea central del módulo es traducir en dos direcciones:

```
  OBJETOS en memoria                       FILAS en la base de datos
  ───────────────────                      ─────────────────────────
  Entrenador  ──── guardar_partida() ────▶  tabla "partidas"
  Pokemon(s)                               tabla "pokemones"
              ◀──── cargar_partida()  ────
```

---

## 2. Resumen de los cambios

| Archivo | Cambio |
|---|---|
| `persistencia.py` (nuevo) | Crea la BDD, guarda, lista y carga partidas. |
| `main.py` | Ya no pide el nombre ni el Pokémon inicial directamente: llama a `iniciar_partida()`. Se agrega la opción **7. Guardar partida** y "Salir" pasa a ser la **8**. |
| `pokemon.py` | Solo cambió una línea en blanco (sin efecto en el comportamiento). |

---

## 3. Conceptos básicos de `sqlite3` en Python

Todas las funciones siguen el mismo patrón de 5 pasos:

```python
conexion = sqlite3.connect("pokedex.db")  # 1. Abrir (o crear) el archivo
cursor = conexion.cursor()                # 2. Obtener un cursor para ejecutar SQL
cursor.execute("SQL ...", (valores,))     # 3. Ejecutar instrucciones
conexion.commit()                         # 4. Confirmar cambios (solo si escribiste)
conexion.close()                          # 5. Cerrar la conexión
```

| Elemento | Qué hace |
|---|---|
| `connect()` | Abre el archivo `.db`. Si no existe, lo crea vacío. |
| `cursor()` | Objeto con el que mandas instrucciones SQL y lees resultados. |
| `execute(sql, tupla)` | Ejecuta una instrucción. Los `?` se reemplazan por los valores de la tupla. |
| `fetchone()` | Devuelve **una** fila como tupla, o `None` si no hubo resultados. |
| `fetchall()` | Devuelve **todas** las filas como lista de tuplas (lista vacía si no hay). |
| `commit()` | Guarda definitivamente los cambios (INSERT/UPDATE/DELETE). **Sin commit, no se guarda nada.** |
| `lastrowid` | El `id` que SQLite le asignó a la última fila insertada. |

### ¿Por qué se usan `?` en lugar de f-strings?

```python
# ✅ Correcto (consulta parametrizada)
cursor.execute("SELECT ... WHERE nombre_entrenador = ?", (entrenador.nombre,))

# ❌ Peligroso
cursor.execute(f"SELECT ... WHERE nombre_entrenador = '{entrenador.nombre}'")
```

Con `?`, SQLite trata el valor como **dato**, nunca como código SQL. Esto evita errores con nombres que tengan comillas (ej. `O'Brien`) y previene **inyección SQL**.

> ⚠️ Detalle de sintaxis: `(entrenador.nombre,)` lleva coma porque debe ser una **tupla de un elemento**. Sin la coma, `(entrenador.nombre)` es solo un string entre paréntesis.

---

## 4. El modelo de datos (las tablas)

Se crean en `crear_bdd()` con `CREATE TABLE IF NOT EXISTS` (si la tabla ya existe, no hace nada; por eso se puede llamar cada vez que inicia el programa).

### Tabla `partidas` — una fila por entrenador

| Columna | Tipo | Significado |
|---|---|---|
| `id_partida` | INTEGER PRIMARY KEY AUTOINCREMENT | Identificador único, lo genera SQLite (1, 2, 3...). |
| `nombre_entrenador` | TEXT **UNIQUE** | No puede haber dos partidas con el mismo nombre. |
| `fecha_guardado` | TEXT | Fecha y hora del último guardado. |

### Tabla `pokemones` — una fila por Pokémon de cada partida

| Columna | Significado |
|---|---|
| `id_pokemon` | Identificador único de la fila. |
| `nombre`, `descripcion`, `ataque`, `defensa`, `vida`, `nivel`, `evolucion` | Copia directa de los atributos del objeto. |
| `tipo` | Texto como `"Agua"` o `"Fuego"`. Sirve para saber **qué clase** recrear al cargar. |
| `evoluciones` | La lista convertida a texto: `"Squirtle,Wartortle,Blastoise"`. |
| `atrapado` | `0` o `1` (SQLite no tiene tipo booleano). |
| `es_actual` | `1` = es el Pokémon principal del entrenador; `0` = está en la lista de atrapados. |
| `id_partida` | **Llave foránea**: indica a qué partida pertenece este Pokémon. |

### Relación entre tablas (1 a muchos)

```
partidas                         pokemones
┌────────────┬─────────┐         ┌────────────┬────────────┬───────────┬────────────┐
│ id_partida │ nombre  │         │ id_pokemon │ nombre     │ es_actual │ id_partida │
├────────────┼─────────┤         ├────────────┼────────────┼───────────┼────────────┤
│     1      │ Ash     │◀────────│     1      │ Charmander │     1     │     1      │
│            │         │◀────────│     2      │ Treecko    │     0     │     1      │
│     2      │ Misty   │◀────────│     3      │ Squirtle   │     1     │     2      │
└────────────┴─────────┘         └────────────┴────────────┴───────────┴────────────┘
```

Una partida tiene **muchos** Pokémon; cada Pokémon pertenece a **una** partida.

> 💡 La columna `es_actual` es lo que permite meter en **una sola tabla** tanto `entrenador.pokemon` como `entrenador.atrapados`, y luego separarlos al cargar.

---

## 5. Función por función

### 5.1 `obtener_tipo(pokemon)` — de objeto a texto

```python
for numero in TIPOS:
    nombre, clase = TIPOS[numero]     # ej. ("Agua", PokemonAgua)
    if isinstance(pokemon, clase):
        return nombre                  # "Agua"
return None
```

**Problema que resuelve:** SQLite no puede guardar "una clase de Python". Hay que guardar un texto que la identifique.

**¿Qué es `isinstance(obj, Clase)`?** Devuelve `True` si `obj` es una instancia de `Clase` **o de alguna subclase** suya.

```python
p = PokemonAgua()
isinstance(p, PokemonAgua)   # True
isinstance(p, Pokemon)       # True  (PokemonAgua hereda de Pokemon)
isinstance(p, PokemonFuego)  # False
```

Esto es **polimorfismo/herencia** en acción (tema central de POO). Funciona correctamente aquí porque todas las clases de tipo (`PokemonAgua`, `PokemonFuego`, ...) son "hermanas": ninguna hereda de otra.

Reutiliza el diccionario `TIPOS` de [pokemones.py](../../pokemones.py), así no se duplica la lista de tipos.

---

### 5.2 `guardar_partida(entrenador)` — de objetos a filas

Flujo:

```
¿Ya existe una partida con este nombre?
        │
   ┌────┴────┐
  SÍ         NO
   │          │
   │          └─▶ INSERT en partidas
   │              id_partida = cursor.lastrowid
   │
   ├─▶ UPDATE fecha_guardado
   └─▶ DELETE todos sus pokemones
        │
        ▼
INSERT del Pokémon actual   (es_actual = 1)
INSERT de cada atrapado     (es_actual = 0)
        │
        ▼
commit() y close()
```

Puntos clave:

1. **Buscar antes de insertar.** Como `nombre_entrenador` es `UNIQUE`, insertar dos veces el mismo nombre daría error. Por eso primero se hace `SELECT` y se decide si es partida nueva o existente.

2. **¿Qué es `lastrowid`?** Al hacer `INSERT` en una tabla con `AUTOINCREMENT`, SQLite inventa el `id`. `cursor.lastrowid` te dice cuál fue, para poder usarlo como `id_partida` en los Pokémon que se insertan después.

3. **Estrategia "borrar y volver a insertar".** Al sobrescribir una partida, en lugar de averiguar qué Pokémon cambiaron, se borran **todos** los de esa partida y se insertan de nuevo con su estado actual. Es simple y siempre deja la BDD igual que la memoria.

4. **Conversiones de tipos** (Python → SQLite):

   | En Python | En la BDD | Cómo |
   |---|---|---|
   | `["Squirtle", "Wartortle"]` | `"Squirtle,Wartortle"` | `",".join(lista)` |
   | `True` / `False` | `1` / `0` | `int(valor)` |
   | instancia de `PokemonAgua` | `"Agua"` | `obtener_tipo()` |
   | `datetime.now()` | `"2026-11-24 18:30:00"` | `.strftime("%Y-%m-%d %H:%M:%S")` |

5. **Todo se confirma con un solo `commit()`** al final: o se guarda todo, o nada.

---

### 5.3 `mostrar_partidas()` — listar con un JOIN

```sql
SELECT partidas.id_partida, partidas.nombre_entrenador,
       partidas.fecha_guardado, pokemones.nombre
FROM partidas
INNER JOIN pokemones ON partidas.id_partida = pokemones.id_partida
WHERE pokemones.es_actual = 1
```

- `INNER JOIN` "pega" cada fila de `partidas` con las filas de `pokemones` que tengan el mismo `id_partida`.
- `WHERE es_actual = 1` se queda solo con el Pokémon principal, así sale **una línea por partida**.

Resultado ejemplo: `1 Ash 2026-11-24 18:30:00 Charmander`

Devuelve la lista de partidas para que `iniciar_partida()` sepa si hay algo que cargar.

---

### 5.4 `cargar_partida(id_partida)` — de filas a objetos

Es el proceso inverso a guardar:

1. Busca el nombre del entrenador. Si no existe → `None`.
2. Crea `Entrenador(nombre)` (sin Pokémon todavía).
3. Lee todas las filas de `pokemones` de esa partida.
4. Por cada fila:
   - Desempaqueta columnas por **posición** (`pokemon[0]` = nombre, `pokemon[1]` = tipo, ...). El orden lo define el `SELECT`.
   - Convierte de vuelta: `"A,B,C".split(",")` → lista; `bool(atrapado)` → booleano.
   - **Texto → clase:** recorre `TIPOS` buscando el que tenga ese nombre (`"Agua"` → `PokemonAgua`).
   - Reconstruye el objeto con `crear_pokemon(clase, ...)` (la misma función "fábrica" que usa el resto del juego).
   - Si `es_actual == 1` → `entrenador.pokemon`; si no → `entrenador.atrapados.append(...)`.

> 💡 **Idea POO importante:** la BDD no guarda objetos, guarda **datos**. Al cargar se crean objetos **nuevos** de la clase correcta, y gracias a eso vuelven a tener sus métodos (`hablar()`, `entrenar()`, `detallesPokemon()`...). Los métodos viven en la clase, no en la BDD.

---

### 5.5 `iniciar_partida()` — el punto de entrada

```
crear_bdd()
mostrar_partidas()
   │
   ├─ ¿Hay partidas y el usuario quiere cargar (s)?
   │     └─ pide ID → cargar_partida(ID)
   │           ├─ OK → return entrenador   ✅ (juego continúa)
   │           └─ falla → sigue abajo
   │     (ValueError si escribe letras en vez de número → sigue abajo)
   │
   └─ Partida nueva:
         pide nombre → elegir_pokemon_inicial()
         Entrenador(nombre, pokemon)
         guardar_partida(entrenador)   ← se guarda de inmediato
         return entrenador
```

El `try/except ValueError` atrapa el error de `int("abc")` para que el programa no truene si el usuario escribe algo que no es número.

---

## 6. Cambios en `main.py`

```python
from persistencia import iniciar_partida, guardar_partida
...
entrenador = iniciar_partida()      # antes: input + elegir_pokemon_inicial + Entrenador(...)
if entrenador is None:
    return
nombre = entrenador.nombre
mi_pokemon = entrenador.pokemon
```

- Toda la lógica de "¿nuevo o cargar?" se movió a `persistencia.py`. `main.py` solo recibe un `Entrenador` listo. Esto es **separación de responsabilidades**: `main` maneja el menú, `persistencia` maneja la BDD.
- Nueva opción del menú: `7` → `guardar_partida(entrenador)`. Guardar es **manual**: si sales con la opción 8 sin guardar, se pierde el progreso desde el último guardado.

---

## 7. Recorrido completo de ejemplo

1. Ejecutas el programa por primera vez → se crea `pokedex.db` con las dos tablas vacías → "No hay partidas guardadas".
2. Escribes `Ash`, eliges Charmander → se inserta `partidas(1, "Ash", fecha)` y `pokemones(Charmander, es_actual=1, id_partida=1)`.
3. Combates y atrapas a Treecko → solo cambia la **memoria** (`entrenador.atrapados`).
4. Opción 7 → como "Ash" ya existe: actualiza fecha, borra sus Pokémon e inserta Charmander (`es_actual=1`) y Treecko (`es_actual=0`).
5. Cierras y vuelves a abrir → ves `1 Ash <fecha> Charmander` → `s` → ID `1` → se reconstruyen ambos objetos y continúas donde te quedaste.

---

## 8. Observaciones y posibles mejoras (buenas para discutir en el examen)

1. **Lista de evoluciones vacía.** Los enemigos de `crear_enemigos()` no tienen evoluciones (`[]`). Al guardar, `",".join([])` da `""`, y al cargar `"".split(",")` da `[""]` (una lista con un string vacío, no una lista vacía). Arreglo posible:
   ```python
   evoluciones = pokemon[8].split(",") if pokemon[8] else []
   ```
2. **`if entrenador is None: return` en `main.py` nunca se activa**, porque `iniciar_partida()` siempre termina devolviendo un entrenador (si falla la carga, crea uno nuevo). No es un error, solo código defensivo.
3. **Los enemigos personalizados (opción 6) no se guardan**; se vuelven a generar al iniciar.
4. **Mismo nombre = misma partida.** Si alguien crea una partida nueva con un nombre existente, el guardado **sobrescribe** la partida anterior con ese nombre.
5. **Conexión repetida.** Cada función abre y cierra su propia conexión. Es correcto y sencillo; una alternativa más elegante es `with sqlite3.connect(...) as conexion:` o una clase `GestorBDD` que encapsule la conexión (más POO).
6. **Llave foránea no forzada.** SQLite no valida `FOREIGN KEY` a menos que se ejecute `PRAGMA foreign_keys = ON`. Aquí no afecta porque el código siempre usa un `id_partida` válido.

---

## 9. Preguntas de repaso

1. ¿Qué pasa si olvidas `conexion.commit()` en `guardar_partida`?
2. ¿Para qué sirve `cursor.lastrowid` y en qué momento se usa?
3. ¿Por qué `nombre_entrenador` es `UNIQUE` y cómo afecta eso a `guardar_partida`?
4. ¿Qué diferencia hay entre `fetchone()` y `fetchall()`?
5. ¿Por qué se guarda el **tipo** como texto y cómo se recupera la clase al cargar?
6. ¿Qué hace `isinstance` y por qué `isinstance(PokemonAgua(), Pokemon)` es `True`?
7. ¿Para qué sirve la columna `es_actual`?
8. ¿Qué hace el `INNER JOIN` en `mostrar_partidas`?
9. ¿Por qué se usan `?` en vez de f-strings en las consultas?
10. Si un Pokémon guardado tenía `atrapado = 1`, ¿cómo vuelve a ser `True` al cargar?

<details>
<summary>Respuestas</summary>

1. Los cambios no se escriben en el archivo; al cerrar la conexión se descartan.
2. Devuelve el `id` autogenerado de la fila recién insertada; se usa tras crear la partida para asignar ese `id_partida` a sus Pokémon.
3. Evita partidas duplicadas; por eso primero se busca con `SELECT` y se decide entre `UPDATE` o `INSERT`.
4. `fetchone()` da una tupla (o `None`); `fetchall()` da una lista de tuplas.
5. SQLite no guarda clases. Se guarda `"Agua"` con `obtener_tipo()` y al cargar se busca en `TIPOS` la clase con ese nombre.
6. Verifica si un objeto es instancia de una clase o de sus subclases; `PokemonAgua` hereda (indirectamente) de `Pokemon`.
7. Distinguir el Pokémon principal (`1`) de los atrapados (`0`) dentro de la misma tabla.
8. Combina cada partida con sus Pokémon usando `id_partida`, para mostrar el nombre del Pokémon actual junto a la partida.
9. Seguridad (inyección SQL) y manejo correcto de caracteres especiales.
10. Con `nuevo_pokemon.atrapado = bool(atrapado)`.

</details>
