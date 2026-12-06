# Guía de estudio: Manejo de errores y excepciones en la Pokédex

Esta guía explica los cambios hechos para que **el programa nunca se detenga por un error**, qué excepción se maneja en cada archivo y cómo funciona la nueva opción **"Pruebas de Manejo de Errores"**.

---

## 1. Conceptos básicos

### ¿Qué es una excepción?

Es un error que ocurre **mientras el programa se ejecuta**. Si nadie la atrapa, Python detiene el programa y muestra un `Traceback`:

```python
>>> int("Pikachu")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'Pikachu'
```

### La estructura completa `try / except / else / finally`

```python
try:
    resultado = 100 / divisor          # Código que PUEDE fallar
except ZeroDivisionError as error:     # Se ejecuta SOLO si ocurre ese error
    print("No se puede dividir entre 0")
else:                                  # Se ejecuta SOLO si NO hubo error
    print(resultado)
finally:                               # Se ejecuta SIEMPRE, haya error o no
    print("Fin de la operación")
```

| Bloque | ¿Cuándo se ejecuta? | Uso típico |
|---|---|---|
| `try` | Siempre se intenta | El código riesgoso |
| `except Tipo` | Solo si ocurre ese tipo de error | Mostrar mensaje, usar un valor por defecto, reintentar |
| `else` | Solo si **no** hubo error | Lo que depende de que todo saliera bien |
| `finally` | **Siempre** | Liberar recursos: cerrar archivos o conexiones |

### Palabras clave extra

- **`as error`**: guarda la excepción en una variable para poder mostrar su mensaje.
- **`type(error).__name__`**: devuelve el nombre del tipo de error como texto (`"ValueError"`).
- **`raise`**: lanza una excepción a propósito (se usa en `pokemones.py` y `persistencia.py`).
- **`except (A, B)`**: atrapa varios tipos de error en un solo bloque.
- **`except Exception`**: atrapa casi cualquier error. Se usa solo como **red de seguridad**, nunca como única protección.

### Las excepciones también son clases (POO)

Las excepciones forman una **jerarquía de herencia**. Por eso un `except` atrapa también a las **subclases** del tipo indicado:

```
Exception
 ├── ValueError
 ├── TypeError
 ├── AttributeError
 ├── ZeroDivisionError   (hereda de ArithmeticError)
 ├── LookupError
 │    ├── IndexError
 │    └── KeyError
 └── OSError  ( = IOError )
      ├── FileNotFoundError
      ├── PermissionError
      └── IsADirectoryError
```

> 💡 En Python 3, **`IOError` es el mismo objeto que `OSError`** (`IOError is OSError` da `True`). Por eso `except IOError` también atrapa `FileNotFoundError`, `PermissionError` e `IsADirectoryError`.

> ⚠️ **El orden de los `except` importa.** Python usa el **primero** que coincida. Si pones `except IOError` antes de `except FileNotFoundError`, este último nunca se ejecutará. Siempre ve **del más específico al más general**.

---

## 2. Resumen de cambios por archivo

| Archivo | Qué se agregó | Excepciones manejadas |
|---|---|---|
| `errores.py` **(nuevo)** | Funciones de lectura segura (`leer_texto`, `leer_entero`) y el menú de pruebas | `KeyboardInterrupt`, `EOFError`, `ValueError` y 9 pruebas |
| `main.py` | Todos los `input()` usan `leer_texto` / `leer_entero`. Nueva opción **8. Pruebas de Manejo de Errores**; Salir pasa a **9**. Red de seguridad en el menú principal | `Exception` (red de seguridad) |
| `pokemones.py` | Elección del inicial y creación de enemigo protegidas | `ValueError`, `IndexError`, `KeyError` |
| `combate.py` | Elegir enemigo al azar y leer la opción de combate | `IndexError` |
| `pokemon.py` | Evolución de un Pokémon sin nombres de evolución | `IndexError` |
| `persistencia.py` | Revisión del archivo `.db` y todas las operaciones con la base de datos | `FileNotFoundError`, `IOError`, `sqlite3.Error`, `IndexError`, `ValueError`, `AttributeError` |

---

## 3. `errores.py` — la base de todo

### 3.1 `leer_texto(mensaje, permitir_vacio=True)`

**Todo `input()` del programa pasa por aquí.** Así se cumple el requisito de que todos estén protegidos con `try/except`, sin repetir el mismo código en cada archivo.

```python
try:
    texto = input(mensaje).strip()
except KeyboardInterrupt:      # El usuario presionó Ctrl+C
    print("Usa la opción 'Salir' del menú para terminar.")
    texto = ""
except EOFError:               # Se cerró la entrada (Ctrl+D)
    print("Se cerró la entrada de datos. Terminando el programa.")
    sys.exit(0)
```

- **`KeyboardInterrupt`** (Ctrl+C): en lugar de cerrar el programa de golpe, se avisa al usuario y se trata como una opción vacía, o sea, inválida.
- **`EOFError`**: ocurre cuando ya **no hay de dónde leer**. Como el programa no puede seguir pidiendo datos, se termina **de forma controlada** con un mensaje, sin mostrar un `Traceback`.
- **`permitir_vacio=False`**: repite la pregunta si el usuario solo presiona Enter. Se usa para el nombre del entrenador y el del Pokémon.
- **`.strip()`**: quita los espacios al inicio y al final (`" 1 "` → `"1"`).

### 3.2 `leer_entero(mensaje, minimo=None, maximo=None)`

```python
while True:
    texto = leer_texto(mensaje)
    try:
        numero = int(texto)
    except ValueError:
        print(f"'{texto}' no es un número entero válido.")
        continue                 # Vuelve a preguntar
    if minimo is not None and numero < minimo: ...
    elif maximo is not None and numero > maximo: ...
    else:
        return numero
```

- **`ValueError`**: `int("abc")` falla, así que se muestra un mensaje y el `while True` vuelve a preguntar.
- Además valida **rangos**. Por ejemplo, el ataque debe estar entre 1 y 1000. Un número fuera de rango no provoca una excepción, pero sigue siendo un dato inválido y por eso se revisa aparte.

Antes, en `main.py`:

```python
ataque = int(input("Aumento de ataque: "))   # ❌ "abc" cerraba el programa
```

Ahora:

```python
ataque = leer_entero("Aumento de ataque (0-1000): ", 0, 1000)   # ✅ vuelve a preguntar
```

### 3.3 `mostrar_error(error, como_se_manejo)`

Muestra de forma clara **qué tipo de error ocurrió y cómo se manejó**, como pide el punto 3 de la consigna:

```
  >>> Se genero una excepcion controlada <<<
  Tipo de error : ZeroDivisionError
  Mensaje       : division by zero
  Como se manejo: Se atrapo con 'except ZeroDivisionError'. Se toma el promedio como 0.
```

---

## 4. Nueva opción: "Pruebas de Manejo de Errores"

Menú principal actualizado:

```
========== MENU PRINCIPAL ==========
1. Detalles de mi Pokemon
2. Hablar Pokemon
3. Entrenamiento
4. Combatir
5. Ver Pokemon Atrapados
6. Crear Pokemon Enemigo
7. Guardar partida
8. Pruebas de Manejo de Errores   ← NUEVA
9. Ver Registro de Batallas       (se agregó después, ver GUIA_ARCHIVOS_BATALLAS.md)
10. Salir
```

Cada prueba **provoca un error a propósito** con una operación predefinida, lo atrapa y lo explica:

| # | Excepción | Operación que la provoca | Por qué falla |
|---|---|---|---|
| 1 | `ValueError` | `int("Pikachu")` | El texto no representa un número |
| 2 | `IndexError` | `equipo[10]` en una lista de 3 | La posición no existe |
| 3 | `ZeroDivisionError` | `sum([]) / len([])` (promedio de 0 Pokémon) | División entre 0 |
| 4 | `FileNotFoundError` | `open("archivo_que_no_existe.txt", "r")` | El archivo no existe |
| 5 | `IOError` | `open(".", "w")` | `.` es una carpeta, no se puede escribir como archivo (sale `IsADirectoryError`, subclase de `IOError`) |
| 6 | `KeyError` | `tipos["Roca"]` | La llave no está en el diccionario |
| 7 | `TypeError` | `"Nivel " + 5` | No se puede sumar texto con número |
| 8 | `AttributeError` | `None.nombre` | `None` no tiene atributos |
| 9 | `try/except/else/finally` | `100 / divisor` con un número que **tú escribes** | Con `0` entra a `except`; con otro número entra a `else`. `finally` se ejecuta en ambos casos |

### Cómo se elige la prueba (diccionario de funciones)

```python
PRUEBAS = {
    "1": ("ValueError (dato numerico invalido)", prueba_value_error),
    ...
}

try:
    descripcion, prueba = PRUEBAS[opcion]
except KeyError:
    print("Opcion invalida.")
    continue

prueba()     # Se llama a la función guardada en el diccionario
```

- En Python **las funciones son objetos**, así que se pueden guardar en un diccionario y llamarlas después con `()`. Esto evita escribir un `if/elif` muy largo.
- Si el usuario escribe una opción que no está, `PRUEBAS[opcion]` lanza un **`KeyError`** y se muestra "Opción inválida".

---

## 5. Excepciones dentro del juego (no solo en las pruebas)

### 5.1 `main.py` — red de seguridad

```python
try:
    if opcion == "1":
        mi_pokemon.detallesPokemon()
    ...
except Exception as error:
    print(f"[Error inesperado] {type(error).__name__}: {error}")
    print("Regresaste al menú principal y tu partida sigue activa.")
```

Si **cualquier** error que no se previó ocurre dentro de una opción, el usuario regresa al menú en vez de perder su partida. Es la **última línea de defensa**: los errores esperados se manejan antes y de forma específica en cada archivo.

> `except Exception` no atrapa `SystemExit` ni `KeyboardInterrupt`, porque esas no heredan de `Exception`. Por eso el `sys.exit(0)` de `leer_texto` sí termina el programa.

Además se agregó:

```python
if __name__ == "__main__":
    main()
```

Así `main()` solo se ejecuta cuando corres `python main.py`, no cuando otro archivo importa `main`.

### 5.2 `pokemones.py`

**Elegir el Pokémon inicial: `ValueError` + `IndexError`**

```python
try:
    indice = int(opcion) - 1           # "abc" → ValueError
    if indice < 0:
        raise IndexError("indice negativo")
    elegido = iniciales[indice]        # "9"  → IndexError
except ValueError:
    print("No es un número.")
except IndexError:
    print("Ese Pokémon no existe.")
```

- **¿Por qué el `raise IndexError` manual?** Python acepta **índices negativos**: `iniciales[-1]` es el último elemento. Si el usuario escribe `0`, el índice queda en `-1` y elegiría a Bulbasaur sin error. Con `raise` convertimos ese caso en un error que se maneja igual que los demás.

**Crear un enemigo: `KeyError`**

```python
try:
    clase = TIPOS[opcion][1]
except KeyError:
    print("Opción inválida.")
```

Después, ataque, defensa, vida y nivel se leen con `leer_entero(..., 1, 1000)`.

### 5.3 `combate.py` — `IndexError`

```python
try:
    enemigo = random.choice(self.enemigos)
except IndexError:
    print("No hay enemigos disponibles para combatir.")
    return
```

`random.choice([])` lanza `IndexError` si la lista está vacía, lo cual pasa después de derrotar a todos los enemigos. Antes esto se revisaba con un `if`. Ahora se maneja con la excepción, que es justo el caso de "acceder a listas" que pide la consigna.

### 5.4 `pokemon.py` — `IndexError` en la evolución

```python
try:
    self.nombre = self.evoluciones[self.evolucion - 1]
except IndexError:
    print("No hay nombre registrado para esta evolución, conserva su nombre actual.")
```

Los enemigos, como Treecko, se crean **sin lista de evoluciones** (`[]`). Si atrapas uno y llega a nivel 100, buscar su siguiente nombre daría `IndexError`. Ahora evoluciona, pero conserva su nombre.

### 5.5 `persistencia.py`

**`FileNotFoundError` e `IOError` al leer el archivo de la base de datos**

```python
def verificar_archivo_bdd():
    try:
        with open(RUTA_BDD, "rb") as archivo:
            archivo.read(16)
        return True
    except FileNotFoundError:       # 1º el más específico
        print("No se encontró 'pokedex.db'. Se creará uno nuevo.")
        return False
    except IOError as error:        # 2º el más general (permisos, etc.)
        print(f"No se pudo leer 'pokedex.db': {error}")
        return False
```

- `with open(...)` cierra el archivo automáticamente, incluso si ocurre un error.
- `"rb"` significa **leer en modo binario**, porque un `.db` no es texto.
- La primera vez que juegas verás: `[Aviso] No se encontro el archivo 'pokedex.db'. Se creara uno nuevo.`

**`sqlite3.Error` + `finally` + `rollback()`**

Todas las funciones de la base de datos siguen ahora este patrón:

```python
conexion = None
try:
    conexion = sqlite3.connect(RUTA_BDD)
    ...
    conexion.commit()
except sqlite3.Error as error:
    if conexion:
        conexion.rollback()          # Deshace los cambios a medias
    print(f"No se pudo guardar la partida: {error}")
finally:
    if conexion:
        conexion.close()             # Se cierra SIEMPRE
```

- **`sqlite3.Error`** es la clase padre de todos los errores de SQLite: base de datos bloqueada, archivo dañado, tabla inexistente, etc.
- **¿Por qué `conexion = None` antes del `try`?** Si `connect()` falla, la variable nunca se asigna y el `finally` daría `NameError`. Con `None` y el `if conexion:` se evita.
- **`rollback()`**: si se borraron los Pokémon viejos pero falló al insertar los nuevos, `rollback()` regresa la base de datos a como estaba y **no pierdes tu partida guardada**.
- **`finally` + `close()`**: antes, si había un error, la conexión se quedaba abierta. Ahora siempre se cierra.

**Datos dañados al cargar: `except (IndexError, ValueError, AttributeError)`**

```python
try:
    nombre = pokemon[0]                                       # IndexError si falta la columna
    evoluciones = pokemon[8].split(",") if pokemon[8] else []
    clase = buscar_clase(tipo)
    if clase is None:
        raise ValueError(f"tipo desconocido '{tipo}'")        # Tipo inválido
except (IndexError, ValueError, AttributeError) as error:
    print(f"Se omitió un Pokémon con datos dañados ({error}).")
    continue
```

Si una fila de la base de datos viene mal, **solo se salta ese Pokémon** y el resto de la partida se carga normalmente.

> 🐛 **Bug corregido** (mencionado en la guía de persistencia): `"".split(",")` daba `[""]` en lugar de `[]`. Ahora se usa `if pokemon[8] else []`.

**Otros cambios en `persistencia.py`:**
- Se agregó `insertar_pokemon()` para no repetir el mismo `INSERT` dos veces.
- Se agregó `buscar_clase()` para separar la búsqueda de la clase a partir del tipo.
- `RUTA_BDD = "pokedex.db"` es una constante, así el nombre del archivo está escrito en un solo lugar.
- Si la partida cargada no tiene Pokémon principal, se devuelve `None` y se crea una partida nueva.

---

## 6. Cómo probarlo tú mismo

| Prueba | Qué escribir | Qué deberías ver |
|---|---|---|
| Nombre vacío | Solo presiona Enter en "¿Cómo te llamas?" | `Este campo no puede quedar vacío.` |
| Letras en un número | `abc` al elegir el Pokémon inicial | `'abc' no es un número...` |
| Índice fuera de rango | `9`, `0` o `-1` al elegir el inicial | `Ese Pokémon no existe...` |
| Entrenamiento personalizado | `x` y luego `-5` | Dos mensajes de error y vuelve a preguntar |
| Opción de menú inválida | `perro` en cualquier menú | `Opción inválida...` |
| ID de partida inválido | `abc` y luego `99` | Error de número y luego `No se encontró la partida` |
| Ctrl+C en un menú | Ctrl+C | Aviso y el menú sigue |
| Pruebas | Opción `8` y luego del `1` al `9` | El tipo de error y cómo se manejó |

---

## 7. Preguntas de repaso

1. ¿Qué diferencia hay entre `else` y `finally` en un bloque `try`?
2. ¿Por qué `except IOError` atrapa un `FileNotFoundError`?
3. ¿Qué pasaría si en `verificar_archivo_bdd` se pusiera `except IOError` **antes** de `except FileNotFoundError`?
4. ¿Por qué se usa `raise IndexError` cuando el índice es negativo?
5. ¿Para qué sirve `conexion.rollback()`?
6. ¿Por qué se inicializa `conexion = None` antes del `try`?
7. ¿Por qué `except Exception` en el menú principal no impide que `sys.exit(0)` cierre el programa?
8. ¿Qué excepción lanza `random.choice([])`?
9. ¿Qué ventaja tiene guardar funciones en el diccionario `PRUEBAS` en lugar de usar `if/elif`?
10. ¿Por qué se centralizan todos los `input()` en `leer_texto()`?

<details>
<summary>Respuestas</summary>

1. `else` se ejecuta solo si **no** hubo error; `finally` se ejecuta **siempre**.
2. Porque `FileNotFoundError` hereda de `OSError`, y en Python 3 `IOError` es `OSError`.
3. `FileNotFoundError` nunca se ejecutaría: Python usa el primer `except` que coincida, y `IOError` coincide primero.
4. Porque Python acepta índices negativos sin error (`lista[-1]` es el último). Sin el `raise`, la opción `0` elegiría a Bulbasaur.
5. Deshace los cambios que no se confirmaron con `commit()`, para que una partida no quede guardada a medias.
6. Si `connect()` falla, la variable no existiría y el `finally` lanzaría `NameError`.
7. Porque `sys.exit()` lanza `SystemExit`, que no hereda de `Exception`.
8. `IndexError`.
9. El código es más corto, es fácil agregar pruebas nuevas, y una opción inválida se detecta con un `KeyError`.
10. Para no repetir el mismo `try/except` en cada lectura y garantizar que **ningún** `input()` quede sin protección.

</details>
