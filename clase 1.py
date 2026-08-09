print("hello world, bienvenidos a el curso de python")
print("este es mi primer script de python")

altura = int(input("Ingresa la altura de la pirámide: "))

for i in range(1, altura + 1):
    esapcios =" " * (altura - i)
    astericos = "*" * (2 * i - 1)
    print(esapcios +  astericos)
    
    # print(" " * (altura - i) + "*" * (2 * i - 1))

