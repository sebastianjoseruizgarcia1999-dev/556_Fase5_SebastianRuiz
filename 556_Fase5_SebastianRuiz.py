# Sebastian José Ruíz García
# Codigo original
# Grupo: 556
# Programa: Fundamentos de programacion 
# Evaluacion final POA


# creamos una matriz que contenga 6 productos con diferentes categorias

tabla_productos = [
    
    ["bandeja paisa", "comida colombiana", 34000],
    ["pizza", "comida italiana", 15000],
    ["ajiaco", "comida colombiana", 12500],
    ["lasagna", "comida italiana", 23000],
    ["arroz con pollo", "comida colombiana", 45000],
    ["ravioli", "comida italiana", 42000],
]

# definimos cada indice de la matriz, asignando un numero a cada columna

columna_producto = 0
columna_categoria = 1
columna_precio = 2
columna_precio_final = 3

# Solicitamos al usuario que escriba la categoria objetivo
respuesta = str(input("Escriba la categoria objetivo a la que se le realizará el descuento (en minuscula y separado por un espacio)"))

# creamos un ciclo While con try/except que repita la intruccion de solicitar el umbral de precios, en caso de que el usuario escriba un valor invalido

while True: 
    
    try:
        descuento_definido = int(input("Escriba el precio umbral al que aplicará el descuento"))
        break
    except Exception as error:
        print(f"Se ha presentado un error de tipo {error}, Por favor verifique el valor ingresado")


# definimos una funcion para calcular el precio final de un producto
def precio_final (precio = columna_precio, categoria = columna_categoria, producto = columna_producto, categoria_objetivo = respuesta, matriz = tabla_productos, descuento = descuento_definido):

    filas = len(matriz)
    matriz_resultado = []
    
# Creamos un ciclo for con una instruccion if/else, que analice el umbral y la categoria, establecida y aplique un descuento a los precios que cumplan con las condiciones.
    for i in range(filas):
        nueva_fila =[]
        
        if  matriz[i][categoria] == categoria_objetivo and  matriz[i][precio] > descuento:
            nueva_fila = matriz[i].copy()
            calculo_descuento = (matriz[i][precio]*15)/100
            descuento_aplicado = matriz[i][precio] - calculo_descuento
            nueva_fila.append(f"{descuento_aplicado}:Descuento realizado del 15%")
            matriz_resultado.append(nueva_fila)
        else:
            nueva_fila = matriz[i].copy()
            nueva_fila.append(f"{matriz[i][precio]}: Sin descuento aplicado")
            matriz_resultado.append(nueva_fila)

    # la funcion retorna una nueva matriz, llamada matriz_resultado
    return matriz_resultado

matriz_resultado = precio_final()
cantidad_filas = len(matriz_resultado)

# Aplicamos una instruccion for para imprimir en consola los resultados obtenidos.
for i in range (cantidad_filas): 
    print(f"Producto: {matriz_resultado[i][columna_producto]} // Precio base: ${matriz_resultado[i][columna_precio]} // Precio final: ${matriz_resultado[i][columna_precio_final]}")




