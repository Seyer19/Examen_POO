# Guía de estudio: Lectura y escritura de archivos (Unidad 5) — Registro de batallas

Esta guía explica cómo el juego **guarda cada combate en un archivo `.txt`** y cómo la nueva opción del menú **lee y muestra** esos archivos, incluyendo el manejo de `FileNotFoundError` e `IOError`.

---

## 1. Resumen de los cambios

| Archivo | Cambio |
|---|---|
| `registro_batallas.py` **(nuevo)** | La clase `RegistroBatalla` (escribir) y las funciones `listar_batallas`, `leer_batalla` y `menu_registro_batallas` (leer). |
| `combate.py` | Al iniciar un combate crea un `RegistroBatalla`, anota cada turno y al final guarda el archivo con el resultado. |
| `main.py` | Nueva opción **9. Ver Registro de Batallas**; Salir pasa a ser la **10**. |
| `.gitignore` | Se agregó `batallas/` para no subir a GitHub los archivos que genera cada partida. |

Los archivos se guardan dentro de una carpeta **`batallas/`**, que se crea automáticamente junto a `main.py`:

```
Examen_POO/
├── main.py
├── ...
└── batallas/
    ├── batalla_24-11-26_23-19.txt
    └── batalla_24-11-26_23-25.txt
```

---

## 2. Conceptos básicos de archivos en Python

### Abrir un archivo con `open()`

```python
with open(ruta, modo, encoding="utf-8") as archivo:
    ...
```

| Modo | Significado | Si el archivo no existe | Si ya existe |
|---|---|---|---|
| `"r"` | Leer (*read*) | ❌ `FileNotFoundError` | Lo lee |
| `"w"` | Escribir (*write*) | Lo crea | ⚠️ **Borra** su contenido y escribe desde cero |
| `"a"` | Agregar al final (*append*) | Lo crea | Escribe al final, sin borrar |
| `"rb"` | Leer en binario | ❌ `FileNotFoundError` | Lo lee como bytes |

### ¿Por qué usar `with`?

```python
with open("archivo.txt", "w") as archivo:
    archivo.write("Hola")
# Aquí el archivo YA está cerrado, aunque haya ocurrido un error adentro
```

`with` cierra el archivo **automáticamente** al salir del bloque, incluso si ocurre una excepción. Es lo mismo que escribir un `try/finally` con `archivo.close()`, pero más corto.

### ¿Por qué `encoding="utf-8"`?

El archivo lleva acentos y signos como `é`, `ñ` y `¡` ("Pokémon", "Daño", "¡Victoria!"). `utf-8` es la codificación que entiende esos caracteres en cualquier sistema operativo. Si escribes con una codificación y lees con otra, los acentos salen mal o aparece un `UnicodeDecodeError`.

### Métodos que usamos

| Método | Qué hace |
|---|---|
| `archivo.write(texto)` | Escribe el texto. **No** agrega el salto de línea por sí solo. |
| `archivo.read()` | Lee **todo** el contenido como un solo string. |
| `"\n".join(lista)` | Une una lista de líneas en un solo texto separado por saltos de línea. |

### Funciones del módulo `os`

| Función | Qué hace |
|---|---|
| `os.makedirs("batallas", exist_ok=True)` | Crea la carpeta. Con `exist_ok=True` no marca error si ya existe. |
| `os.path.join("batallas", "x.txt")` | Arma la ruta `batallas/x.txt` con el separador correcto (`/` en Mac, `\` en Windows). |
| `os.path.exists(ruta)` | `True` si el archivo o la carpeta existen. |
| `os.listdir("batallas")` | Lista los nombres de los archivos de la carpeta. Lanza `FileNotFoundError` si la carpeta no existe. |
| `os.path.getmtime(ruta)` | Fecha de la última modificación del archivo. Se usa para ordenar. |

---

## 3. Escritura: la clase `RegistroBatalla`

### La idea

En lugar de abrir el archivo en cada turno, el registro **va juntando las líneas en una lista** (`self.lineas`) durante la pelea, y al terminar las escribe **todas de una sola vez**:

```
Inicio del combate ──▶ RegistroBatalla(...)        lineas = ["=== COMBATE ===", "Entrenador: Ash", ...]
Cada turno         ──▶ nuevo_turno()               lineas += ["== TURNO 1 =="]
                   ──▶ registrar_ataque(...)        lineas += ["Charmander usa ataque normal", "Daño de ataque: 60", ...]
Fin del combate    ──▶ guardar(resultado)           escribe la lista completa en batalla_dd-mm-aa_HH-MM.txt
```

**Ventajas:** solo se abre el archivo una vez, y si hay un error de escritura ocurre en un solo lugar, donde está el `try/except`.

> 💡 **POO:** el registro es un **objeto con estado**: la fecha, las líneas y el número de turno viven dentro de él. `Combate` lo guarda como atributo (`self.registro`) y le "avisa" lo que pasa. Esto es **composición**: un `Combate` *tiene un* `RegistroBatalla`.

### Métodos

| Método | Qué agrega al archivo |
|---|---|
| `__init__(entrenador, mio, enemigo)` | El encabezado: `=== COMBATE ===`, el entrenador, ambos Pokémon y sus atributos **antes** de pelear. También guarda la fecha y hora de inicio. |
| `nuevo_turno()` | `== TURNO N ==` |
| `registrar_ataque(atacante, defensor, dano, especial, es_mio)` | Quién atacó y cómo, el daño y los stats del defensor después del golpe. |
| `registrar(texto)` | Una línea libre, por ejemplo `"Salamence pasa su turno"`. |
| `guardar(resultado)` | El resultado, la fecha y la línea final, y escribe el archivo. |

### La función `atributos(pokemon)`

```python
def atributos(pokemon):
    return (f"Ataque: {pokemon.ataque} | Defensa: {pokemon.defensa} | "
            f"Vida: {pokemon.vida} | Nivel: {pokemon.nivel} | Evolucion: {pokemon.evolucion}")
```

La consigna pide "Detalles: (solo atributos)". No se puede usar `detallesPokemon()` porque esa función **imprime** en pantalla y no **devuelve** texto. Esta función devuelve un string que sí se puede escribir en el archivo.

### El nombre del archivo con la fecha

```python
self.fecha = datetime.now()                         # se toma al INICIAR la batalla
base = f"batalla_{self.fecha.strftime('%d-%m-%y_%H-%M')}"
# → "batalla_27-10-25_16-45"
```

| Código | Significado | Ejemplo |
|---|---|---|
| `%d` | Día (2 dígitos) | `27` |
| `%m` | Mes (2 dígitos) | `10` |
| `%y` | Año con **2** dígitos | `25` |
| `%Y` | Año con **4** dígitos | `2025` |
| `%H` | Hora (00–23) | `16` |
| `%M` | Minutos | `45` |

- En el **nombre del archivo** se usa `%y` y guiones: `batalla_27-10-25_16-45.txt`. Los `:` no se permiten en nombres de archivo en Windows.
- **Dentro** del archivo se usa `%Y` y `:` → `Fecha y hora de la batalla: 27-10-2025 16:45`, igual que el ejemplo de la consigna.

**¿Y si hay dos batallas en el mismo minuto?** Tendrían el mismo nombre y el modo `"w"` **borraría** la primera. Para evitarlo, `nombre_archivo()` revisa con `os.path.exists` y agrega un número:

```
batalla_27-10-25_16-45.txt      ← primera batalla
batalla_27-10-25_16-45_2.txt    ← segunda batalla en el mismo minuto
```

### Guardar con manejo de errores (`IOError`)

```python
try:
    os.makedirs(CARPETA_BATALLAS, exist_ok=True)
    ruta = self.nombre_archivo()
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write("\n".join(self.lineas) + "\n")
except IOError as error:
    print(f"[Error] No se pudo guardar el registro de la batalla: {error}")
    print("El combate cuenta igual, solo no quedó guardado en archivo.")
    return None
```

Si no hay permisos de escritura o el disco está lleno, se muestra un mensaje y **el juego sigue**. El combate ya ocurrió, así que el Pokémon atrapado sigue atrapado. Lo único que se pierde es el archivo.

---

## 4. Cambios en `combate.py`

### Dónde se anota cada cosa

```python
def iniciar(self):
    ...
    self.registro = RegistroBatalla(self.entrenador, mio, enemigo)   # 1. Encabezado

    while ...:
        opcion = leer_texto(...)
        if opcion not in ("1", "2", "3", "4"):
            continue                       # Una opción inválida NO cuenta como turno

        self.registro.nuevo_turno()        # 2. == TURNO N ==
        ...
        self.atacar(mio, enemigo)          # 3. atacar() anota el ataque y los stats
        ...
        self.registro.guardar(resultado)   # 4. Al terminar, escribe el archivo
```

- Antes, la validación de la opción estaba en el `else` del final. Se movió **al principio** para que una opción inválida no abra un turno vacío en el archivo.
- `atacar()` ahora también llama a `registrar_ataque()`. Como `atacar()` se usa para los dos Pokémon, el registro funciona igual para mi ataque y para el del enemigo.

### ¿Cómo sabe si ataca mi Pokémon o el enemigo?

```python
es_mio = atacante is self.entrenador.pokemon
```

`is` compara si son **el mismo objeto en memoria**, no solo si tienen los mismos datos. El formato pide líneas distintas en cada caso:

| Si ataca mi Pokémon (`es_mio=True`) | Si ataca el enemigo (`es_mio=False`) |
|---|---|
| `Charmander usa ataque normal` | `Salamence usa ataque normal` |
| `Daño de ataque: 60` | `Charmander recibe ataque de 350` |
| `Stats de Salamence -> Defensa: ... \| Vida: ...` | `Stats de Charmander -> Defensa: ... \| Vida: ...` |

### Los posibles resultados

| Situación | Texto en el archivo |
|---|---|
| Ganaste y lo atrapaste | `¡Victoria!, Has derrotado al Pokémon enemigo y lo has atrapado!` |
| Ganaste pero escapó | `¡Victoria!, Has derrotado al Pokémon enemigo, pero escapó de la Pokébola.` |
| Perdiste | `¡Derrota!, Charmander ha sido derrotado por Salamence.` |
| Huiste | `Huiste del combate.` |

Para distinguir los dos tipos de victoria, `intentar_atrapar()` ahora **devuelve** `True` o `False` (antes no devolvía nada).

### Ejemplo real generado por el programa

```
=== COMBATE ===
Entrenador: Ash
Pokémon: Charmander
Detalles: Ataque: 60 | Defensa: 40 | Vida: 100 | Nivel: 1 | Evolucion: 1
Enemigo: Salamence
Detalles Enemigo: Ataque: 350 | Defensa: 220 | Vida: 450 | Nivel: 75 | Evolucion: 3
== TURNO 1 ==
Charmander usa ataque especial (Lanzallamas)
Daño de ataque: 90
Stats de Salamence -> Defensa: 130 | Vida: 450
Salamence pasa su turno
== TURNO 2 ==
Charmander usa ataque especial (Lanzallamas)
Daño de ataque: 90
Stats de Salamence -> Defensa: 40 | Vida: 450
Salamence pasa su turno
== TURNO 3 ==
Charmander usa ataque especial (Lanzallamas)
Daño de ataque: 90
Stats de Salamence -> Defensa: 0 | Vida: 400
Salamence usa ataque normal
Charmander recibe ataque de 350
Stats de Charmander -> Defensa: 0 | Vida: 0
Resultado: ¡Derrota!, Charmander ha sido derrotado por Salamence.
Fecha y hora de la batalla: 24-11-2026 23:19
--------------------------
```

> Fíjate cómo funciona el daño: primero se descuenta de la **Defensa** y, cuando llega a 0, el sobrante se resta de la **Vida** (`aplicar_dano`). Por eso en el turno 3 la defensa bajó de 40 a 0 y la vida de 450 a 400 (90 − 40 = 50 de sobrante).

---

## 5. Lectura: opción "9. Ver Registro de Batallas"

### `listar_batallas()`

```python
try:
    archivos = os.listdir(CARPETA_BATALLAS)
except FileNotFoundError:
    return []            # La carpeta no existe: aún no hay batallas
except IOError as error:
    print(...)           # Por ejemplo, sin permisos para ver la carpeta
    return []
```

- Se queda solo con los archivos que empiezan con `batalla_` y terminan en `.txt`.
- Los ordena por **fecha de modificación**. No se ordenan por nombre porque el nombre empieza con el **día**: `batalla_01-12-25` quedaría antes que `batalla_27-11-25`.

### `leer_batalla(nombre_archivo)` — aquí está el manejo de errores pedido

```python
try:
    with open(ruta, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
except FileNotFoundError:        # 1. El archivo no existe
    print("No se encontró el archivo ...")
except UnicodeDecodeError:       # 2. Existe, pero no es texto válido (dañado)
    print("El archivo está dañado ...")
except IOError as error:         # 3. Cualquier otro problema de lectura
    print(f"Ocurrió un problema al leer ...: {error}")
```

| Excepción | Cuándo ocurre | Cómo provocarla para probar |
|---|---|---|
| `FileNotFoundError` | El archivo no existe | Escribe un nombre inventado, como `abc` |
| `UnicodeDecodeError` | El archivo tiene bytes que no son texto UTF-8 | Guarda una imagen renombrada como `batalla_x.txt` en `batallas/` |
| `IOError` (`IsADirectoryError`, `PermissionError`...) | Es una carpeta, no hay permisos, etc. | Crea una **carpeta** llamada `batalla_x.txt` dentro de `batallas/` |

> ⚠️ **Orden de los `except`:** `FileNotFoundError` va **antes** de `IOError` porque es su subclase. Si `IOError` fuera primero, atraparía también el "no encontrado" y nunca se vería el mensaje específico. `UnicodeDecodeError` hereda de `ValueError`, no de `IOError`, por eso necesita su propio `except`.

### `menu_registro_batallas()`

```
===== REGISTRO DE BATALLAS =====
1. batalla_24-11-26_23-19.txt
2. batalla_24-11-26_23-25.txt
0. Regresar al menu principal
Elige el numero de la batalla o escribe el nombre del archivo:
```

Acepta dos formas de elegir:

1. **Un número** → se busca en la lista. Si no existe, `IndexError` → `"No existe la batalla número 99."`
   - Como en el Pokémon inicial, un índice negativo (por ejemplo `00` → `-1`) se convierte en `IndexError` con `raise`. Así no se abre la última batalla por accidente.
2. **Un nombre de archivo** (con o sin `.txt`) → se intenta abrir directamente. Si no existe, salta el `FileNotFoundError`. Esta opción hace fácil **probar** ese error.

---

## 6. Pruebas realizadas

Todas se hicieron en una copia aparte del proyecto, y en ningún caso se detuvo el programa:

| # | Prueba | Resultado |
|---|---|---|
| 1 | Ver el registro sin haber peleado | `Aún no hay batallas registradas...` |
| 2 | Combate con derrota | Archivo creado con el formato correcto (ejemplo de la sección 4) |
| 3 | Combate con victoria y captura | `Resultado: ¡Victoria!, Has derrotado al Pokémon enemigo y lo has atrapado!` |
| 4 | Dos batallas en el mismo minuto | Se creó `..._2.txt`; la primera no se borró |
| 5 | Opción inválida dentro del combate (`zzz`) | No se contó como turno ni se escribió en el archivo |
| 6 | Leer `abc` (no existe) | `FileNotFoundError` → `No se encontró el archivo 'abc.txt'` |
| 7 | Leer una carpeta llamada `batalla_carpeta.txt` | `IOError` → `[Errno 21] Is a directory` |
| 8 | Leer un archivo con bytes basura | `UnicodeDecodeError` → `El archivo está dañado...` |
| 9 | Elegir la batalla `99` y `00` | `IndexError` → `No existe la batalla número ...` |
| 10 | Guardar con la carpeta sin permisos de escritura | `IOError` → `Permission denied`, el juego continuó |

### Cómo repetir las pruebas 7, 8 y 10 tú mismo (en la terminal, desde la carpeta del proyecto)

```bash
mkdir batallas/batalla_carpeta.txt                       # Prueba 7: una carpeta disfrazada de .txt
printf '\xff\xfe\x00basura' > batallas/batalla_danado.txt # Prueba 8: archivo dañado
chmod 555 batallas                                        # Prueba 10: quita el permiso de escritura
# ...juega un combate y revisa los mensajes...
chmod 755 batallas                                        # Regresa los permisos
rm -r batallas/batalla_carpeta.txt batallas/batalla_danado.txt   # Limpia
```

---

## 7. Preguntas de repaso

1. ¿Qué diferencia hay entre abrir un archivo en modo `"w"` y en modo `"a"`?
2. ¿Por qué se usa `with open(...)` en lugar de `open()` y `close()`?
3. ¿Por qué el nombre del archivo usa `-` en la hora y no `:`?
4. ¿Qué diferencia hay entre `%y` y `%Y` en `strftime`?
5. ¿Qué pasaría si dos batallas se guardaran en el mismo minuto sin la función `nombre_archivo()`?
6. ¿Por qué `RegistroBatalla` junta las líneas en una lista en vez de escribir en el archivo en cada turno?
7. ¿Por qué `except FileNotFoundError` debe ir antes de `except IOError`?
8. ¿Por qué `UnicodeDecodeError` necesita su propio `except`?
9. ¿Qué hace `os.makedirs(..., exist_ok=True)` y qué pasaría sin `exist_ok=True`?
10. ¿Por qué no se reutilizó `detallesPokemon()` para escribir los atributos en el archivo?

<details>
<summary>Respuestas</summary>

1. `"w"` borra el contenido anterior y escribe desde cero; `"a"` agrega al final sin borrar.
2. `with` cierra el archivo automáticamente, aunque ocurra un error dentro del bloque.
3. Windows no permite `:` en los nombres de archivo.
4. `%y` da el año con 2 dígitos (`25`); `%Y` con 4 (`2025`).
5. La segunda se escribiría con el mismo nombre en modo `"w"` y **borraría** la primera.
6. Para abrir el archivo una sola vez y tener el manejo de errores de escritura en un solo lugar.
7. Porque `FileNotFoundError` es subclase de `IOError`; si `IOError` va primero, lo atrapa y el mensaje específico nunca se muestra.
8. Porque hereda de `ValueError`, no de `IOError`, así que `except IOError` no lo atrapa.
9. Crea la carpeta si no existe. Sin `exist_ok=True`, la segunda vez lanzaría `FileExistsError`.
10. Porque `detallesPokemon()` imprime en pantalla y devuelve `None`; para escribir en el archivo se necesita una función que **devuelva** el texto.

</details>
