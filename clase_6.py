### ciclo for y while


#### ciclo for en rango
# for i in range(6) : #es el numero de veces que se repetira el codigo
#     print("caja "+ str(i)+ ' Procesada.')


####Ciclo For en una lista
# for i in ['Diego','Ana','Juan']:     #  "[]" son para listas cada elemento va dentro de '' o ""
#                                        # {i} actua como contenedor del numero de elemento  
#     print(f"Nombre del alumno : {i}")  # f le dise a pytho que la cadena de texto tiene codigo que evaluar 


### Suma de los primeros 1000 numero.
# Suma = 0
# for i in range(1,1001):   # el primer valor si se considera el sengundo valor se considera tope por eso se agraga 1 osea 1001
#     print(f"El numero que se va a sumar es {i}")
#     Suma = Suma+i 
    
# print(f"La suma de los primeros 1000 numeros es: {Suma}")    


#### Ciclo while se ejecuta hasta que una condicion sea falsa 
bateria = 100
pasos = 0
# while bateria > 0:
#     print(f"El robot ha dado {pasos} pasos y le  queda {bateria} de bateria.")
#     pasos += 1
#     bateria -= 10


while bateria < 1000:
    print(f"El robot ha dado {pasos} pasos y le  queda {bateria} de bateria.")
    pasos += 1
    bateria -= 10
