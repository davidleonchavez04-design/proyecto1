print("-----CALCULADORA-----")
print("Elije un numero:")
print("1.- SUMA")
print("2.- RESTA")
print("3.- MULTIPLICACION")
print("4.- DIVISION")

usuario = int(input("Que número elijes: "))
if usuario == 1:

    numero1 = int(input("Primer número: "))
    numero2 = int(input("Segundo número: "))

    suma = numero1 + numero2
    print("La suma es: ",suma)

elif usuario == 2:
     
     numero1 = int(input("Primer número: "))
     numero2 = int(input("Segundo número: "))

     resta = numero1 - numero2
     print("La resta es: ",resta)

elif usuario == 3:
     numero1 = int(input("Primer número: "))
     numero2 = int(input("Segundo número: "))
     
     multiplicacion = numero1 * numero2
     print("La division es: ",multiplicacion)

elif usuario == 4:
     numero1 = int(input("Primer número: "))
     numero2 = int(input("Segundo número: "))
     
     division = numero1 / numero2
     print("La division es: ",division)
else:
     print("esoge otro número")