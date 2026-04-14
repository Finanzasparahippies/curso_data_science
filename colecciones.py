#Listas
frutas = ["manzana", "platano", "cereza"]
print(frutas)

frutas.append("naranja")
print(frutas)

print(frutas[1])

frutas[1] = "kiwi"
print(frutas)

#Tuplas
vehiculos = ("automovil", "bicicleta", "motocicleta")
print (vehiculos)

# vehiculos[1] = "autobus"

#Diccionarios
persona = {
    "nombre" : "Juan",
    "edad" : 30,
    "ciudad" : "Madrid"
}

print (persona)

#Acceder al diccionario
print(persona["nombre"])

#Modificando elemento
persona["edad"] = 31

#Añadiendo un nuevo par Clave-Valor
persona["profesion"] = "Ingeniero"

print (persona)