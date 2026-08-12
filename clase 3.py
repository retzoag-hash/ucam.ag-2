"""
exploracion de variables string y sus metos
"""

# definicion de variables string

# indexacion de caracteres en strings
nombre = "Mariano"
# print(nombre)
# print(nombre[0]) # muestra la primera letra de la variable nombre
# print(nombre[-1]) # mustra la ultima letra de la variable nombre
# print(nombre[0:3]) # muestra las letras de la posicion 0 hasta la 3 de la variable nombre

# # inmutabilidad de las variables string
# # ejemplo 
# print("caracter a cambiar  ", nombre[-1]) 
# # nombre[-1] = "a" no se puede cambiar el valor de un variable string

# #slicing de string
# print(nombre[1:4])

# upper cambia las todas las letras a mayusculas
print(nombre.upper())

# lower ca|cambia todas las letras a minusculas
print(nombre.lower())

## title cambia la primera letra de cada palabra a muyuscula
print("y cuando desperte, el dinosaurio seguia ahi".title())

# strip, lstrip y rstrip elimina el espacio en blanco al inicio y al final del string
nombre = "Diego "
print(nombre.strip() == "Diego") # strip hace quitar espacios de ambos lados, lstrip quita espacios de izquierda # rstrip quita esapcios de derecha 


# repleace  remplaza un caracter por otro

enunciado = "El carro viejo de mitio es muy feo"
print(enunciado)
print(enunciado.replace("viejo", "nuevo").replace("feo", "bonito"))

# funciones de comparacion 

variable = '10'

# print(variable.isnumeric())
# print(int(variable)+100)
# print(variable.isalpha()) # isalpha() devulve true si todos los caracteres de la cadena son letras y hay al menos un carcter de lo contrario devulve falso. 
# print(variable.isalnum()) # isalnum() devulve true si todos los caracteres de la cadena son alfanumericos  y hay al menos un carcter de lo contrario devulve falso. 
# print(variable.startswith('1')) # startswith() devulve si la cadena termina con el valor especifico, de lo contrario devulve false
# print(variable.endswith('p')) # endswhith() devulve tru si la cadena termina con el valor especifico, de lo contrario devulve false
frase = "el perro de san roque no tiene rabo"
print(frase.split(" "))