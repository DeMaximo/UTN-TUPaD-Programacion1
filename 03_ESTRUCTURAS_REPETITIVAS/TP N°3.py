
# -----------------------------------------------------------------------------------------------------------
# Ejercicio 1— “Caja del Kiosco” 
# -----------------------------------------------------------------------------------------------------------


# import os
# precio_final_con = 0
# precio_final_sin = 0
# resumen_ticket=""

# nombre_cliente=input("Ingresu su nombre: ")

# while not nombre_cliente.isalpha():
#     os.system("cls")
#     print("ERROR! ingrese un nombre real (solo caracteres): \n\n")
    
#     nombre_cliente=input("Ingresu su nombre: ")

# cant_productos=input("Ingrese la cantidad de productos a comprar: ")

# while not cant_productos.isdigit():
#     print("ERROR! ingrese una cantidad con numeros enteros: \n\n")

#     cant_productos=input("Ingrese la cantidad de productos a comprar: ")

# for i in range (1, int(cant_productos)+1):
#     precio=input(f"Ingrese el precio del {i} producto: ")
#     while not precio.isdigit():
#         print("ERROR! ingrese un precio con numeros enteros: \n\n")
#         precio=input("Ingrese el precio del producto: ")
    
#     if precio.isdigit():
#         precio = int(precio)

#     descuento=input("¿Este producto tiene descuento ? (s/n): ")
#     while not descuento.isalpha():
#         descuento=input("ERROR! Ingrese una opcion correcta (si / no): ")

#     if (descuento == 'Si' or descuento == 'si' or descuento == 'S' or descuento == 's'):
#         precio_final_con = precio_final_con + precio*0.90
#         precio_final_sin += precio

#     elif(descuento == 'No' or descuento == 'no' or descuento == 'N' or descuento == 'n'):
#         precio_final_con += precio
#         precio_final_sin += precio
    
#     resumen_ticket += f"Producto {i} - Precio: {precio} DESCUENTO (s/n): {descuento}\n"

# ahorro = precio_final_sin-precio_final_con


# print(f"\n\nCliente : {nombre_cliente}")
# print(resumen_ticket)

# print(f"El precio final con descuentos es de: {precio_final_con}")
# print(f"El precio final sin descuentos es de: {precio_final_sin}")
# print(f"El ahorro es de: {ahorro}")

# -----------------------------------------------------------------------------------------------------------
# Ejercicio 2  — “Acceso al Campus y Menú Seguro” 
# -----------------------------------------------------------------------------------------------------------

# import os
# usuario = "alumno"
# clave ="python123"
# contador=1
# opcion=""
# while contador<4:
#     os.system("cls")
#     usuario_correcto=input("\nBienvenido! \nPara ingresar introduzca su usuario y contraseña.\nUsuario: ")
#     clave_correcta=input("Ingrese su contraseña: ")

#     if usuario_correcto==usuario and clave_correcta == clave:
#         print("ha ingresado correctamente!") 
        
        
        
#         while opcion!="4":
#             os.system("cls")
#             opcion=input("\t\t-------- MENU ----------\t\t\n\n1. Ver estado de inscripción\n2. Cambiar clave \n3. Mensaje motivacional\n4. Salir ")
#             if opcion.isdigit():
                 
#                 if opcion=="1":
#                     os.system("cls")
#                     print("INSCRIPTO!")
#                     input("\n\nPresion una tecla para volver al menu...")

#                 elif opcion=="2":
#                     clave_original=input("Para cambiar la clave, primero ingrese su clave actual: ")

#                     if clave_original==clave:
#                         clave_nueva=input("Ingrese su clave nueva: ")
#                         clave_confirmacion=input("Confirme su clave nueva: ")
#                         while True:
#                             if clave_nueva==clave_confirmacion:
#                                 clave = clave_nueva
#                                 print("Ha cambiado su contraseña correctamente!")
#                                 break
#                             else:
#                                 os.system("cls")
#                                 input("ERROR! las claves no coinciden.")
#                                 break

#                     else:
#                         os.system("cls")
#                         input("ERROR! las claves no coinciden.")

#                 elif opcion=="3":
#                     os.system("cls")
#                     print("\n“No hay nada imposible para el que lo intenta.” \n\t\t\t–Alejandro Magno")
#                     input("\n\nPresion una tecla para volver al menu...")
            
#                 else:
#                     os.system("cls")
#                     print("Ingrese una opcion valida. \n\nPresion una tecla para volver al menu...")

    
#     elif contador==3:
#         os.system("cls")
#         print("Cuenta bloqueada")
#         break

#     else:
#         os.system("cls")
#         print(f"Intento {contador}/3 - Usuario: {usuario_correcto}")
#         print("Clave: XXX")
#         print("Error: Credenciales invalidas.")
#         input("\n\nPresion una tecla para volver al menu...")

#         contador = contador + 1

# -----------------------------------------------------------------------------------------------------------
# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)” 
# -----------------------------------------------------------------------------------------------------------
      


# import os

# nombre_operador = ""
# while nombre_operador == "":
#     nombre_operador = input("Ingrese el nombre del operador (solo letras): ")
#     if not nombre_operador.isalpha():
#         print("Error: El nombre solo debe contener letras.")
#         nombre_operador = ""

# lunes1 = ""
# lunes2 = ""
# lunes3 = ""
# lunes4 = ""

# martes1 = ""
# martes2 = ""
# martes3 = ""

# while True:
#     os.system("cls")
#     print(f"Operador actual: {nombre_operador}")
#     print("\t\t ------------ ALTA : MENU ---------------\n\n")
#     print("1. RESERVAR TURNO")
#     print("2. CANCELAR TURNO")
#     print("3. VER AGENDA DEL DIA")
#     print("4. VER RESUMEN GENERAL")
#     print("5. CERRAR SISTEMA\n")

#     opcion = input("Selecciona una opcion: ")

#     if opcion == "1":
#         os.system("cls")
#         turno_dia = input("Elija un dia (1=Lunes / 2=Martes): ")
#         if turno_dia == "1" or turno_dia == "2":
#             nombre_paciente = input("Ingrese el nombre del paciente (solo letras): ")
#             if nombre_paciente.isalpha():
#                 if turno_dia == "1":
#                     if nombre_paciente == lunes1 or nombre_paciente == lunes2 or nombre_paciente == lunes3 or nombre_paciente == lunes4:
#                         print("El paciente ya tiene un turno asignado este día.")
#                     elif lunes1 == "":
#                         lunes1 = nombre_paciente
#                         print("Paciente ingresado en Turno 1.")
#                     elif lunes2 == "":
#                         lunes2 = nombre_paciente
#                         print("Paciente ingresado en Turno 2.")
#                     elif lunes3 == "":
#                         lunes3 = nombre_paciente
#                         print("Paciente ingresado en Turno 3.")
#                     elif lunes4 == "":
#                         lunes4 = nombre_paciente
#                         print("Paciente ingresado en Turno 4.")
#                     else:
#                         print("No hay cupos libres para el Lunes.")
#                 else:
#                     if nombre_paciente == martes1 or nombre_paciente == martes2 or nombre_paciente == martes3:
#                         print("El paciente ya tiene un turno asignado este día.")
#                     elif martes1 == "":
#                         martes1 = nombre_paciente
#                         print("Paciente ingresado en Turno 1.")
#                     elif martes2 == "":
#                         martes2 = nombre_paciente
#                         print("Paciente ingresado en Turno 2.")
#                     elif martes3 == "":
#                         martes3 = nombre_paciente
#                         print("Paciente ingresado en Turno 3.")
#                     else:
#                         print("No hay cupos libres para el Martes.")
#             else:
#                 print("Nombre inválido.")
#         input("\nVolviendo al menu...")

#     elif opcion == "2":
#         os.system("cls")
#         turno_dia = input("Elija dia para cancelar (1=Lunes / 2=Martes): ")
#         nombre_paciente = input("Ingrese el nombre del paciente a borrar: ")
#         cancelado = False
#         if turno_dia == "1":
#             if nombre_paciente != "" and nombre_paciente == lunes1: lunes1 = ""; cancelado = True
#             elif nombre_paciente != "" and nombre_paciente == lunes2: lunes2 = ""; cancelado = True
#             elif nombre_paciente != "" and nombre_paciente == lunes3: lunes3 = ""; cancelado = True
#             elif nombre_paciente != "" and nombre_paciente == lunes4: lunes4 = ""; cancelado = True
#         elif turno_dia == "2":
#             if nombre_paciente != "" and nombre_paciente == martes1: martes1 = ""; cancelado = True
#             elif nombre_paciente != "" and nombre_paciente == martes2: martes2 = ""; cancelado = True
#             elif nombre_paciente != "" and nombre_paciente == martes3: martes3 = ""; cancelado = True
        
#         if cancelado:
#             print("Turno cancelado correctamente.")
#         else:
#             print("No se encontro al paciente.")
#         input("\nVolviendo al menu...")

#     elif opcion == "3":
#         os.system("cls")
#         turno_dia = input("Ver agenda de (1=Lunes / 2=Martes): ")
#         if turno_dia == "1":
#             if lunes1 == "": print("Turno 1: (libre)")
#             else: print(f"Turno 1: {lunes1}")
#             if lunes2 == "": print("Turno 2: (libre)")
#             else: print(f"Turno 2: {lunes2}")
#             if lunes3 == "": print("Turno 3: (libre)")
#             else: print(f"Turno 3: {lunes3}")
#             if lunes4 == "": print("Turno 4: (libre)")
#             else: print(f"Turno 4: {lunes4}")
#         elif turno_dia == "2":
#             if martes1 == "": print("Turno 1: (libre)")
#             else: print(f"Turno 1: {martes1}")
#             if martes2 == "": print("Turno 2: (libre)")
#             else: print(f"Turno 2: {martes2}")
#             if martes3 == "": print("Turno 3: (libre)")
#             else: print(f"Turno 3: {martes3}")
#         input("\nVolviendo al menu...")

#     elif opcion == "4":
#         os.system("cls")
#         ocupados_lunes = 0
#         if lunes1 != "": ocupados_lunes = ocupados_lunes + 1
#         if lunes2 != "": ocupados_lunes = ocupados_lunes + 1
#         if lunes3 != "": ocupados_lunes = ocupados_lunes + 1
#         if lunes4 != "": ocupados_lunes = ocupados_lunes + 1
        
#         ocupados_martes = 0
#         if martes1 != "": ocupados_martes = ocupados_martes + 1
#         if martes2 != "": ocupados_martes = ocupados_martes + 1
#         if martes3 != "": ocupados_martes = ocupados_martes + 1
        
#         disponibles_lunes = 4 - ocupados_lunes
#         disponibles_martes = 3 - ocupados_martes
        
#         print(f"LUNES: {ocupados_lunes} ocupados y {disponibles_lunes} disponibles.")
#         print(f"MARTES: {ocupados_martes} ocupados y {disponibles_martes} disponibles.")
        
#         if ocupados_lunes > ocupados_martes:
#             print("El día con más turnos es el Lunes.")
#         elif ocupados_martes > ocupados_lunes:
#             print("El día con más turnos es el Martes.")
#         else:
#             print("Ambos días tienen la misma cantidad de turnos.")
#         input("\nVolviendo al menu...")

#     elif opcion == "5":
#         print("Cerrando el sistema...")
#         break

# -----------------------------------------------------------------------------------------------------------
# Ejercicio 4  — “Escape Room: La Bóveda” 
# -----------------------------------------------------------------------------------------------------------

# import os

# energia = 100
# tiempo = 12
# cerraduras_abiertas = 0
# alarma = False
# codigo_parcial = ""
# forzados_seguidos = 0

# while True:
#     nombre_agente = input("Ingrese el nombre del agente: ")
#     if nombre_agente.isalpha():
#         break
#     else:
#         print("Error: El nombre debe contener solo letras.")

# while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
#     if alarma and tiempo <= 3:
#         break

#     print("-" * 30)
#     print(f"ESTADO: Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
#     estado_alarma = "ACTIVADA" if alarma else "Apagada"
#     print(f"Alarma: {estado_alarma} | Progreso Código: {codigo_parcial}")
#     print("-" * 30)
    
#     print("1. Forzar cerradura (-20 energía, -2 tiempo)")
#     print("2. Hackear panel (-10 energía, -3 tiempo)")
#     print("3. Descansar (+15 energía, -1 tiempo)")
    
#     opcion = input("Elija una acción (1-3): ")
    
#     if opcion.isdigit() and (opcion == "1" or opcion == "2" or opcion == "3"):
        
#         if opcion == "1":
#             forzados_seguidos += 1
#             energia -= 20
#             tiempo -= 2
            
#             if forzados_seguidos == 3:
#                 print("¡CRÍTICO! La cerradura se trabó.")
#                 alarma = True
#             else:
#                 if energia < 40:
#                     while True:
#                         n_riesgo = input("¡Riesgo de alarma! Elija un número (1-3): ")
#                         if n_riesgo.isdigit() and (n_riesgo == "1" or n_riesgo == "2" or n_riesgo == "3"):
#                             if n_riesgo == "3":
#                                 alarma = True
#                                 print("¡Alarma activada!")
#                             break
#                         else:
#                             print("Número inválido.")

#                 if not alarma:
#                     cerraduras_abiertas += 1
#                     print("¡Cerradura forzada con éxito!")

#         elif opcion == "2":
#             forzados_seguidos = 0
#             energia -= 10
#             tiempo -= 3
            
#             print("Hackeando...")
#             for i in range(4):
#                 codigo_parcial += "A"
#                 print(f"Progreso: {codigo_parcial}")
            
#             if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
#                 cerraduras_abiertas += 1
#                 print("¡Código completado! Cerradura abierta.")

#         elif opcion == "3":
#             forzados_seguidos = 0
#             recuperacion = 15
#             if alarma:
#                 print("Alarma activa: recuperás menos energía.")
#                 recuperacion = 5
            
#             energia += recuperacion
#             if energia > 100:
#                 energia = 100
#             tiempo -= 1
#             print(f"Energía actual: {energia}")
#             input("Presione una tecla para continuar...")
#             os.system("cls")

#     else:
#         print("Opción fuera de rango o inválida.")
#         input("Presione una tecla para volver al menú...")
#         os.system("cls")

# print("\n" + "="*30)
# if cerraduras_abiertas == 3:
#     print(f"VICTORIA: El Agente {nombre_agente} abrió la bóveda.")
# elif alarma and tiempo <= 3:
#     print("DERROTA: Sistema bloqueado por la alarma.")
# elif energia <= 0 or tiempo <= 0:
#     print("DERROTA: Te quedaste sin recursos.")
# print("="*30)

# -----------------------------------------------------------------------------------------------------------
# Ejercicio 5  — “Escape Room:"La Arena del Gladiador" 
# -----------------------------------------------------------------------------------------------------------
# import os
# vida_glad= 100
# vida_enem= 100
# pociones_vida= 3
# daño_pesado=15
# daño_enem=12
# turno_glad=True

# nombre_gladiador=input("Ingrese su nombre de gladiador: ")
# while not nombre_gladiador.isalpha():
#     print("ERROR! ingrese un nombre de gladiador (solo caracteres)...\n\n")

#     nombre_gladiador=input("Ingrese su nombre de gladiador: ")


# while vida_glad > 0 and vida_enem > 0:
#     if turno_glad:
#         os.system("cls")
#         print("\t\t--------- BIENVENIDO A LA ARENA DEL GLADIADOR: MENU ---------\n\n")
#         print(f"{nombre_gladiador}: HP - {vida_glad} vs ENEMIGO: HP - {vida_enem} | Pociones: {pociones_vida}")
#         opcion=input("Eliga una accion\n\n1 - Ataque pesado\n2 - Rafaga veloz\n3 - Curar\n\nOpcion: ")

#         if opcion.isdigit() and opcion == "1":

#             if vida_enem < 20:
#                 daño_pesado_critico = float(daño_pesado * 1.5)
#                 vida_enem -= daño_pesado_critico
#                 input(f"¡ Atacaste al enemigo por {daño_pesado_critico} puntos de daño! ")
                

            
#             else:
#                 vida_enem -= daño_pesado
#                 os.system("cls")
#                 input(f"¡ Atacaste al enemigo por {daño_pesado} puntos de daño")
               
                
        
#         elif opcion.isdigit() and opcion=="2":
#             for i in range(1,4):
#                 os.system("cls")
#                 vida_enem -= 5
#                 print("Golpe conectado por 5 de daño")
#                 input(f"ENEMIGO: HP - {vida_enem}")
            

            
#         elif opcion.isdigit() and opcion=="3":
#             if pociones_vida>0:
#                 vida_glad += 30
#                 pociones_vida -=1
#                 os.system("cls")
#                 input(f"Has recuperos 30 puntos de vida - HP: {vida_glad}")
               
            
#             elif pociones_vida == 0:
#                 input("No tienes pociones ! pierdes el turno")
                
#         else:
#             input("ERROR! ingrese una opcion valida!")
#         turno_glad=False
#     else:
#         if vida_enem>0:
#             os.system("cls")
#             vida_glad -= daño_enem
#             input(f"¡El enemigo te ataco por {daño_enem} puntos de daño!")
#         turno_glad=True
    
# if vida_glad>0:
#     print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla")
# else:
#     print("DERROTA. has caido en combate.")