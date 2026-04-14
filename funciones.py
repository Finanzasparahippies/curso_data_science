def nombre_funcion (parametro):
    resultado = 0
    return resultado + parametro

print (nombre_funcion(1))

def area_circulo(radio):
    pi = 3.14159
    area = pi * (radio ** 2)
    return area

print (area_circulo(5))

radios = [1, 2, 3, 4, 5]
areas = []
for radio in radios:
    areas.append(area_circulo(radio))
    print(areas)
    
areas = map(area_circulo, radios)
print(list(areas))

def es_par(numero):
    return numero % 2 == 0

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numeros_pares = filter(es_par, numeros)

print(list(numeros_pares))

def factorial_sec(numero):
    resultado = 1
    for i in range (1, numero + 1):
        resultado *= i
    return resultado

def factorial_rec(numero):
    if numero == 0:
        return 1
    else:
        return numero * factorial_rec(numero -1)

print ("fac_seq: ", factorial_sec(5))
print ("fac_rec: ", factorial_rec(5))


fun_lam = lambda x: x**2

def fun_norm(x):
    return x ** 2

print (fun_lam(2))
print (fun_norm(2))