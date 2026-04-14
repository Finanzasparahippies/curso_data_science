#Aritmentic Operators
suma = 5 + 3
resta = 10 -2
multiplicacion = 4 * 2
division = 16/2
division_entera = 17//2
modulo = 18%10 
exponenciacion = 2 ** 3
print (f"Suma: {suma}, Resta: {resta}, Multiplicacion: {multiplicacion}, Division: {division}, Operacion Modulo: {modulo}, Division Entera: {division_entera}, Exponenciacion: {exponenciacion}")

#Comparative Operators
equal = (8 == 8)
no_equal = (8 != 5)
grater_than = (10 > 5)
less_than = (5 < 10)
more_or_equal = (8 >= 8)
less_or_equal = (7 <= 8)
print (f"Igual: {equal}, No igual: {no_equal}, Greater Than: {grater_than}, Menor Que: {less_than}, Mas o igual: {more_or_equal}, Menos o Igual: {less_or_equal}")

#Operadores Logicos
logic_and = (True and True)
logic_or = (False or True)
logic_not = (not(False))
print (f"Logic_and: {logic_and}, Logic_or: {logic_or}, Logic_not: {logic_not}")

#Operadores de Asignacion
x = 5
x += 3 #es lo mismo que x = x+3
x -= 2
x *= 2
x /= 3
x %= 3
x **= 3
x //= 2
print (f"Asignaciones -> x: {x}")

#Operadores de identidad
a = [1 , 2, 3]
b = a
c = [1, 2, 3]
print (a is b)
print (a is c)
print (a is not c)
print (f"Identidad: {a is b}, {a is c}, {a is not c}")

#Operadores de Membresia
lista = [1, 2, 3, 4, 5]
print (3 in lista)
print (6 not in lista)
print (f"Membresia: {3 in lista}, {6 not in lista}")

#Operadores Bit a Bit
and_bit = 1 & 1
or_bit = 1 | 1
xor_bit = 1 ^ 1
not_bit = ~1
left_shift = 1 << 2
right_shift = 1 >> 2

print(f"""
Bit a Bit -->
AND: {and_bit}  
OR: {or_bit}  
XOR: {xor_bit}  
NOT: {not_bit} 
<<:  {left_shift}  
>>: {right_shift} 
""")