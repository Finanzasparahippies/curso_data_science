#Estructuras Condicionales
numero = 5

if numero > 0:
    print("El numero es positivo.")
    
numero = -1
if numero > 0:
    print("El numero es positivo")
elif numero < 0:
    print("El numero es negativo.")
else:
    print("El numero es cero.")
    
#Bucles
frutas = ["manzana", "banana", "cereza"]
for fruta in frutas:
    print(fruta)
    
contador = 5 
while contador > 0:
    print(contador)
    contador -= 1
print ("Despegue!")

#Saltos de bucle
for numero in range(1, 10):
    if numero == 5:
        break
    print(numero)

for numero in range (1, 10):
    if numero == 3:
        continue
    print(numero)
    
for numero in range (1, 5):
    if numero == 3:
        pass
    else:
        print(numero)

##Equivalentes
# cuadrados_list = []
# for numero in range (1 ,6):
#     cuadrados_list.append(numero**2) 

cuadrados_list = [x**2 for x in range(1,6)]
print (cuadrados_list)

cuadrados_dict = {x: x**2 for x in range(1, 6)}
print (cuadrados_dict)