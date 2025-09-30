import random

caracteres = "!#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~"

longitud = int(input("de cuantos caracteres es tu contraseña?"))

if longitud < 0:
    print ("la longitud debe ser un numero natural")
    while True:
        longitud = int(input("de cuantos caracteres es tu contraseña?"))
        if longitud > 0:
            break
        else:
            continue
        
contraseña_gen = ""
        
for _ in range(longitud):
    contraseña= random.choice(caracteres)
    contraseña_gen += contraseña
    
print(contraseña_gen)
    
