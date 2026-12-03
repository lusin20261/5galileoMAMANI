print("-----------------------------------")
print("         MI CALCULADORA          ")
print("-----------------------------------")

while True:
    print("")
    print("¿Que operacion deseas realizar?")
    print("1.Sumar")
    print("2.Restar")
    print("3.Muliplicación")
    print("4.División")
    print("5.Radicación")
    print("6.Potencia")
    print("7.Salir")
    print("================================")

    opcion = input("Elige tu opcion uwu xd")

    if opcion == "1":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la suma es:", num1+num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la resta es:", num1-num2)
    elif opcion == "3":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la multiplicación es:", num1*num2)
    elif opcion == "4":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la división es:", num1/num2)
    elif opcion == "5":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la radicacion es:",num1**(1/num2))
        num1 = input("")
        num1 = int()
        num2 = input("")
        num2 = int ()