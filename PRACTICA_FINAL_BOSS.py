def mostrar_leer_opcion():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Total de reproducciones por plataforma")
        print("2. Búsqueda de series por rango de vistas")
        print("3. Actualizar precio de arriendo")
        print("4. Agregar nueva serie")
        print("5. Eliminar serie")
        print("6. Salir")
        print("=====================================")
        try:
            opcion = int(input("Seleccione una opción: "))
            if opcion < 1 or opcion > 6:
                print("Opción no válida")
            else:
                return opcion

        except ValueError:
            print("Solo ingrese números enteros.")

def total_reproducciones(plataforma, diccionario_pelicula, diccionario_metrica):
    plataforma = plataforma.strip().lower()
    cantidad_reproduccion = 0

    for recorrer_pelicula, pelicula in diccionario_pelicula.items():
        if plataforma == pelicula[1].lower():

            for recorrer_metrica, metrica in diccionario_metrica.items():
                if recorrer_pelicula == recorrer_metrica:
                    cantidad_reproduccion += metrica[1]
    print(f"La cantidad de reproducciones de {plataforma}: {cantidad_reproduccion} mil")

def buscar_por_vistas(min_vistas, max_vistas, diccionario_pelicula, diccionario_metrica):
    resultado = []

    for recorrer_metrica, metrica in diccionario_metrica.items():
        vistas = metrica[1]

        if vistas >= min_vistas and vistas <= max_vistas:
            for recorrer_pelicula, pelicula in diccionario_pelicula.items():
                if recorrer_metrica == recorrer_pelicula:
                    resultado.append(f"- {pelicula[0]}--{recorrer_pelicula}")

    if len(resultado) > 0:
        resultado.sort()
        for recorrer in resultado:
            print(recorrer)
    else:
        print("No hay series en ese rango de reproducciones.")

def buscar_codigo(codigo, diccionario_metrica):
    for codigo_metrica in diccionario_metrica.keys():
        if codigo_metrica == codigo:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, diccionario_metrica):
    if buscar_codigo(codigo, diccionario_metrica):
        diccionario_metrica[codigo][0] == nuevo_precio
        return True
    else:
        return False

def validar_codigo(codigo, diccionario_peliculas):
    if codigo == "" or codigo in diccionario_peliculas:
        return False
    else:
        return True
    
def validar_texto(texto):
    if texto.strip() == "":
        return False
    else:
        return True
    
def validar_clasificacion(clasificacion):
    if clasificacion != "TEEN" and clasificacion != "18+":
        return False
    else:
        return True
    
def validar_original(original):
    if original != "s" and original != "n":
        return False
    else:
        return True
    
def validar_numero(numero):
    if numero < 0:
        return False
    else:
        return True
    
def agregar_serie(codigo, titulo, plataforma, genero, clasificacion, original, precio, reproducciones, diccionario_peliculas, diccionario_metricas):
    if codigo in diccionario_peliculas:
        return False
    else:
        diccionario_peliculas[codigo] = [titulo, plataforma, genero, clasificacion, original == "s"]
        diccionario_metricas[codigo] = [precio, reproducciones]
        return True

def eliminar_serie(codigo, diccionario_pelicula, diccionario_metrica):
    if buscar_codigo(codigo, diccionario_pelicula):
        del diccionario_pelicula[codigo]
        del diccionario_metrica[codigo]
        return True
    else:
        return False

peliculas = {
'S001': ['Stranger Things', 'Netflix', 'Ciencia Ficcion', 'TEEN', True],
'S002': ['The Mandalorian', 'Disney+', 'Sci-Fi', 'TEEN', False],
'S003': ['The Boys', 'Prime Video', 'Accion', '18+', False]
}
metricas = {
'S001': [0, 450],
'S002': [2500, 120],
'S003': [0, 890]
}

while True:
    opcion = mostrar_leer_opcion()
    match opcion:
        case 1:
            nombre_plataforma = (input("Nombre de la plataforma: "))
            total_reproducciones(nombre_plataforma, peliculas, metricas)
        case 2:
            try:
                rango_minimo = int(input("Rango minimo: "))
                rango_maximno = int(input("Rango máximo: "))
                if rango_minimo >= 0 and rango_maximno >= 0 and rango_minimo <= rango_maximno:
                    buscar_por_vistas(rango_minimo, rango_maximno, peliculas, metricas)
            except ValueError:
                print("Debe ingresar valores enteros")
        case 3:
            repite = True
            while repite:
                repite = False
                codigo_actualizar = input("Codigo a actualizar: ").strip().upper()
                nuevo_precio = int(input("Nuevo valor: "))

                if actualizar_precio(codigo_actualizar, nuevo_precio, metricas):
                    print(f"Se actualizo {codigo_actualizar}!!!")
                    intento = input("¿Desea actualizar otro precio (s/n)?: " ).strip().lower()

                    if intento == "s":
                        repite = True
                else:
                    print(f"El codigo {codigo_actualizar} no existe")
        case 4:
            codigo = input("Codigo: ").upper().strip()
            if not validar_codigo(codigo, peliculas):
                print("Codigo inválido o ya existe")
                continue

            titulo = input("Titulo: ").strip().capitalize()
            if not validar_texto(titulo):
                print("No debe quedar vació")
                continue

            plataforma = input("Plataforma: ").strip().capitalize()
            if not validar_texto(plataforma):
                print("No debe quedar vació")
                continue

            genero = input("Genero: ").strip().capitalize()
            if not validar_texto(genero):
                print("No debe quedar vació")
                continue

            clasificacion = input("Clasificación (TEEN/18+): ").strip().upper()
            if not validar_clasificacion(clasificacion):
                print("La clasificación debe ser TEEN o 18+")
                continue

            original = input("Original (s/n): ").strip().lower()
            if not validar_original(original):
                print("Debe ingresar s o n")
                continue

            try:
                precio = int(input("Precio: "))
                if not validar_numero(precio):
                    print("El precio debe ser mayor o igual a 0")
                    continue
            except ValueError:
                print("El precio debe ser un número entero.")

            try:
                reproducciones = int(input("Reproducciones: "))
                if not validar_numero(reproducciones):
                    print("Las reproducciones deben ser mayor o igual a 0")
            except ValueError:
                print("Las reproducciones deben ser un número entero")
                continue

            if agregar_serie(codigo, titulo, plataforma, genero, clasificacion, original, precio, reproducciones, peliculas, metricas):
                print("Serie agregada")
            else:
                print("El codigo ya existe")
        case 5:
            codigo_eliminar = input("Codigo a eliminar: ").upper()
            eliminado = eliminar_serie(codigo_eliminar, peliculas, metricas)

            if eliminado == True:
                print(f"El codigo {codigo_eliminar} ha sido eliminado")
            else:
                print(f"El codigo {codigo_eliminar} no existe")
        case 6:
            print("Programa finalizado.")
            break