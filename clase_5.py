# if_ else

print("LLegas a una nueva ciudad")

viajar_1=input("deseas viajar a otra ciudad? (si/no): ")
viajar_2=input("deseas viajar a la segunda ciudad? (si/no): ")
viajar_3=input("deseas viajar a la tercera ciudad? (si/no): ")

if viajar_1 =="si":                                             # if es el iniciador en la difurcacion
    print("continua ala siguente ciudad 1.")                   
elif viajar_2 =="si":
    print("continua ala siguente ciudad 2.")                   # elif se puede usar cuantas veces sea nesesario
elif viajar_3 =="si":
    print("continua ala siguente ciudad 3.")
else:
    print("Gracias por la visita, vulve pronto.")              # else se utilisa para terminar
    