cantidadd_salas = 30

while True:

    print("==== MENÚ ====")
    print("1) Salas Disponibles")
    print("2) Reservar Salas")
    print("3) Liberar Salas")
    print("4) Historial")
    print("5) Salir")

    while True:
        try: 
            opcion = int(input("Ingrese una opción: "))
            break
        except:
            print("Debe ingresar una opción válida")
    
    if opcion == 1:
        print("La cantidad de salas disponibles es: ",reserva_salas)
    elif opcion == 2:
        try:
            reserva = int(input("¿Cuantas salas quiere reservar?: "))
            if cantidadd_salas > reserva:
                reserva_salas = cantidadd_salas - reserva
                print("Tus salas han sido reservadas, salas restantes disponibles: ",reserva_salas)
            elif reserva <= 0:
                print("La cantidad de salas debe ser un numero entero positivo")
            elif cantidadd_salas < reserva:
                print("No existen salas suficientes")                
            else:
                break
        except:
            print("La cantidad de salas debe ser un numero entero positivo")
    elif opcion == 3:
        try:
            liberadas = int(input("Ingrese el numero de salas a liberar: "))
            if reserva < liberadas:
                print("Tienes menos salas reservadas")
            elif  liberadas > 0 :
                print("Proceso exitoso, cantidad de salas libres: ",reserva_salas + liberadas)
            elif liberadas <= 0:
                print("La cantidad debe ser un numero entero positivo")
            else:
                break
        except:
            print("La cantidad debe ser un numero entero positivo")

    elif opcion == 4:
        print("Opción 4")
    elif opcion == 5:
        print("Gracias por utilizar el sistema")
        break
    else:
        print("Opción Invalida")

