"""
Clase 2 del curso de utel python fundamentos.

varaibles
tipi texto = string (e.g " hello ward")
tipo numeros entero = int (e.g 121250)
tipo numeros decimal = floot (e.g 3.33333)
tipo booleanos = bool (e.g true, false)
listas =  lists (e.g [ 1,2,3,4], ["a", "b", "c" ] )
tuplas = tuples (e.g (1, 2, 3 ) , ("a", "b", "c" )) # en este caso las tuplas no se pueden modificar y se diferensean con () parentesis
diccionarios = dictionaries (e.g {"clave": "valor"}, {"nombre": "juan", "edad": 30}) # se implementa llaves
...
..
.
muchos mas tipos de datos y estructuras de datos pytho
""" 

print("bienvenido al sistema")
nombre = input("ingresa tu nombre:")
edad = int(input("ingresa tu edad:"))

paridad = edad%2

edad_float =float(edad)

print("Usuario registrado con exito")
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"paridad: {paridad}")
print(f"Edad en float: {edad_float}")
print(F"Variable booleana: {edad > 18}")
mis_datos = [nombre, edad, paridad, edad_float, edad > 18]
mis_datos_tupla = (nombre, edad, paridad, edad_float, edad > 18)
mis_datos_diccionario = {"nombre": nombre, "edad": edad, "paridad": paridad, "edad_float": edad_float, "mayor de edad ": edad > 18}

#identofica el error
precio_base = 1000
descaunto = "200"

print("el precio final es:" + str(precio_base-int(descaunto)))