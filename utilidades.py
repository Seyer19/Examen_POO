def leer_entero(mensaje, minimo, maximo):
    while True:
        texto = input(mensaje)

        if texto.isdigit():
            numero = int(texto)
            if numero >= minimo and numero <= maximo:
                return numero

        print(f"Opcion invalida. Escribe un numero del {minimo} al {maximo}.")


def barra(valor):
    cantidad = valor // 50
    return "#" * cantidad