

# 1) Crear un programa que imprima por pantalla el mensaje: “Hola Mundo!”. 

# print("Hola mundo!")

# -----------------------------------------------------------------------------

# 2) Crear un programa que pida al usuario su nombre e imprima por pantalla un saludo usando 
# el nombre ingresado. Por ejemplo: si el usuario ingresa “Marcos”, el programa debe imprimir 
# por pantalla “Hola Marcos!”. Consejo: esto será más sencillo si utilizas print(f…) para 
# realizar la impresión por pantalla. 

# nombre = input("Ingrese su nombre: ")
# print(f"Hola {nombre}!")

# -----------------------------------------------------------------------------

# 3) Crear un programa que pida al usuario su nombre, apellido, edad y lugar de residencia e 
# imprima por pantalla una oración con los datos ingresados. Por ejemplo: si el usuario ingresa 
# “Marcos”, “Pérez”, “30” y “Argentina”, el programa debe imprimir “Soy Marcos Pérez, tengo 30 
# años y vivo en Argentina”. Consejo: esto será más sencillo si utilizas print(f…) para realizar 
# la impresión por pantalla. 

# nombre = input("Bienvenido! Ingrese su nombre: ")
# apellido = input("\nAhora su apellido: ")
# edad = int(input("\ningrese su edad: "))
# residencia = input("\ny por ultimo su residencia: ")

# print(f"Hola! soy {nombre}, tengo {edad} años y vivo en {residencia}")

# -----------------------------------------------------------------------------

# 4) Crear un programa que pida al usuario el radio de un círculo e imprima por pantalla su área y 
# su perímetro. 

# import math

# radio = float(input("Ingrese el radio del area a saber: "))

# area = math.pi * radio * radio

# print(f"El area del radio ingresado es {area}")

# -----------------------------------------------------------------------------

# 5) Crear un programa que pida al usuario una cantidad de segundos e imprima por pantalla a 
# cuántas horas equivale. 

# segundos = float(input("Ingrese los segundos a convertir a horas: "))

# horas = segundos / 3600

# print(f"Los {segundos} ingresados equivalen a {horas} horas")

# -----------------------------------------------------------------------------

# 6) Crear un programa que pida al usuario un número e imprima por pantalla la tabla de 
# multiplicar de dicho número.  

# num = int(input("Ingrese un numero: "))

# print(f"La tabla de multiplicar del numero {num} sera la siguiente: \n")
# print(f"{num} X 1 = {num*1}")
# print(f"{num} X 2 = {num*2}")
# print(f"{num} X 3 = {num*3}")
# print(f"{num} X 4 = {num*4}")
# print(f"{num} X 5 = {num*5}")
# print(f"{num} X 6 = {num*6}")
# print(f"{num} X 7 = {num*7}")
# print(f"{num} X 8 = {num*8}")
# print(f"{num} X 9 = {num*9}")
# print(f"{num} X 10 = {num*10}")

# -----------------------------------------------------------------------------

# 7) Crear un programa que pida al usuario dos números enteros distintos del 0 y muestre por 
# pantalla el resultado de sumarlos, dividirlos, multiplicarlos y restarlos. 

# num1 = int(input("Ingrese el primer numero para realizar las operaciones aritmeticas: "))
# num2 = int(input("Ingrese el segundo numero: "))

# print(f"Las operaciones aritmeticas de los numeros {num1} y {num2} seran las siguientes: ")

# print(f"SUMA : {num1} + {num2} = {num1+num2}")
# print(f"RESTA : {num1} - {num2} = {num1-num2}")
# print(f"MULTIPLICACION: {num1} * {num2} = {num1*num2}")
# print(f"DIVISION : {num1} / {num2} = {num1/num2}")

# -----------------------------------------------------------------------------

# 8) Crear un programa que pida al usuario su altura y su peso e imprima por pantalla su índice 
# de masa corporal. Tener en cuenta que el índice de masa corporal se calcula del siguiente 
# modo:  

# altura = float(input("Ingrese su altura (en metros): "))
# peso = float(input("Ingrese su peso: "))

# IMC = peso / (altura * altura)

# print(f"Su indice de masa corporal es de: {IMC}")

# -----------------------------------------------------------------------------

# 9) Crear un programa que pida al usuario una temperatura en grados Celsius e imprima por 
# pantalla su equivalente en grados Fahrenheit. Tener en cuenta la siguiente equivalencia: 

# tempc = float(input("Ingrese la temperatura en Celsius a convertir: "))

# tempf = 9/5 * tempc + 32

# print(f"Los {tempc} grados celsius equivalen a {tempf} grados farenheit.")

# -----------------------------------------------------------------------------

# 10) Crear un programa que pida al usuario  3 números e imprima por pantalla el promedio de 
# dichos números.

# num1= float(input("Ingrese el primer numero: "))
# num2= float(input("Ingrese el segundo numero: "))
# num3= float(input("Ingrese el tercer numero: "))


# promedio = (num1 + num2 + num3) / 3

# print(f"El promedio de los numeros ingresados: {num1}, {num2}, {num3}, es de {promedio}")