# fundamentos y arreglos unidimencionales. sesion_1

# Objetivos

# Entender quw es una estructura de datos y por que la usamos.

# Ccomprender que es un arreglo (vector) y como se declara, llena y recorre.

# practicar acceso por indice, e introducir insercion, borrado y búsqueda a nivel conceptual.

#Que es una estructura de datos?
#son formas de organizar los datos para poder usarlos de manera eficiente...(es como ordenar nuestra abitacion: cajones de las medias 
# contienen medias, perchas:colgar camisas, pantalones y etc.)

#problemas sin estructura: tengo 50 notas sueltas... encontrar "la de matematicas" toma minutos.

#con estructura (arreglo): las guardo en un cajos con separadores nemerados. ahora
#se exactamente donde mirar.

#Arreglo. (cajon con casilleros)

#definimos un arreglo como una coleccion ordenada de elementos del mismo tipo.
#esto es para leguaje copilados, no interpretado, de tipodo estricto, fuertemente tipados, sin inferencia de tipo.

# Indices empiezan desde 0 donde el primer cajon es 0.

#Tamaño fijo, al crearlo se decide cuantos espacios va a tener.

# notas = [15, 18, 12, 20, 17]
#print(notas[1]) 

# como recorremos un arreglo?
# para i desde 0 hasta n-1:
#      mostrar notas [i]

# for i in range(len(notas)):
#     print(f"-> {notas[i]}")

# llenados de arreglos
# entrada simulada

# edades = [0]*5
# valores = [21, 18, 25, 19, 30]
# for i in range(5):
#     edades[i] = valores [i]
#     print(edades)
# print(edades)
# print(valores)    
    
# Actualizaciones por indice

# nombres = ["ana", "luis", "mar", "sofi"]
# print(nombres)
# nombres[1] = "carlos"
# print(nombres[1])    
# print(nombres)

# nombres = ["ana", "luis", "mar", "sofi"]
# print(nombres)
# indice =  int(input("que posicion quieres cambiar}?: "))
# nombres[indice] = input("A quien vamos a ingresar: ")
# print(nombres)

# incercion y borrado (version simple)

# Insercion conseptual: si hay espacio, "corro elementos ala derecha y pongo el primero".

# Borrado conceptual: "corro elementos" a la izquierda para tapar algun hueco.
#Nota... el leguajes con listas dinamicas como python esto no es necesario.

# arr = [10, 20, 30, 40, None]
# #Insertar un 25 en la posicion 2.
# for i in range(3, -1, -1): #3, 2, 1, 0.
#     arr[i+1]=arr[i]
#     print(arr)
# arr[2] = 25
# print(arr)    



