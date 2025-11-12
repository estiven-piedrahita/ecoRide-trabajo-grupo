# Datos para ingresar nombre del usuario
usuario = input("Ingrese su nombre ").upper()
print(f"Hola {usuario}, Bienvenido a EcoRide")

# Para hacer el punto 3. pago, me toco crear estas varibales globales ya utilizadas en el codigo
# para poder ser llamadas por fuera y que me arroje los mismos valores ya ingresados en el punto 1.Alquilar Bicicletas.
opcionUsuario = None
valorUsuario = None
minutos = 0
opcionPago = None
totalAPagar = 0


# ciclo while donde el programa corre hasta darle salir
while True:

    # Precios base de las bicicletas
    precioEstandar = 100
    precioPremium = 200
    
    # Menu de opciones para elegir el servicio
    print()
    print("1. Alquilar Bicicleta")
    print("2. Consultar Tarifas")
    print("3. Pagar")
    print("4. Salir")
    
    # ingreso de datos de la opcion a escoger
    opcion = input("\nElige una opcion ")
    
    # Condiciones despues del menu de opciones
    if opcion == "1":
        
        # En una variable se guarda el tipo de bicicleta elegida, y se pasa a minusculas con la funcion .lower()
        opcionUsuario = input("\nBicicletas disponibles (estandar / premium)\n--- Ingresa cual servicio deseas --- ").lower()

        # se validan los datos ingresados en el paso anterior.
        # se guardan en una variable nueva.
        # se deja un menaje de error por si los datos ingresados son incorrectos
        # el continue deja seguir el programa si todo funciona bien.
        if opcionUsuario == "estandar":
            valorUsuario = precioEstandar
        elif opcionUsuario == "premium":
            valorUsuario = precioPremium
        else:
            print("Elige un valor correcto")
            continue
        
        # un ciclo while que me intera el ensayo y error con " try y except "" al ingresar datos numericos.
        while True:
            try:
                minutos = int(input("\nIngrese el tiempo de uso en minutos: "))
                if minutos <= 0:
                    print("Ingrese el valor en numero positivo")
                else:
                    break
            except ValueError:
                print("Debes ingresar un valor numerico correcto")
        
        # Calcular el costo del servicio escogido y tiempo de uso    
        totalServicio = valorUsuario * minutos
        
        # Metodos de pago a elegir
        print("\n---- Metodo de Pago ----")
        print("Efectivo")
        print("Tarjeta")
        print("puntos")
        
        # Campo para ingresar el valor del menu del metodo de pago
        opcionPago = input("\nIngrese su metodo de pago ").lower()
        
        # Campo para ingresar el valor si es semana o fin de semana.
        dia = input("\nEs fin de semana? si / no ").lower()
        
       
        # Bloque de codigo pa ingresar si fue tarde o no la devolucion
        # En la "Linea 1", se resume de una manera mas practica, se llama "operador ternario"
        # en la Linea 2, es la forma tradicional de hacer el condicional.
        
        # ----- Linea 1 -----
        devolucion = input("\n¿Devolvió la bicicleta tarde? si / no: ").lower()
        multa = 10000 if devolucion == "si" else 0
        
        # ----- Linea 2 -----
        # if devolucion == "si":
        #     multa = 10000
        # else:
        #     multa = 0
            
        # declaracion de las variables a usar en los descuentos y recargos.
        # descuento1 es para aplicar el 10% por ser mas de 60 min y pago con tarjeta.
        # descuento2 es para aplicar el 0% por poco tiempo de uso y por pagar con puntos.
        # recargoFinSemana es aplicar el 0% si es en semana, sino procede a aplicar el 5% de recargo.
        descuento1 = 0
        descuento2 = 0
        recargoFinSemana = 0
        
        # Bloque de codigo que verifica las condiciones establecidas del tiempo de uso y metodo de pago
        # para aplicar los descuentos y multas si lo requiere
        if minutos > 60 and opcionPago == "tarjeta":
            descuento1 = totalServicio * 0.10
        elif minutos < 10 and opcionPago == "puntos":
            descuento2 = 0
        
        # igual que el anterior, se usa el operador ternario para aplicar el recargo de fin de semana 
        recargoFinSemana = totalServicio * 0.05 if dia == "si" else 0    
        # if dia == "si":
        #     recargoFinSemana = totalServicio * 0.05
        
        # Calculo del total a pagar por el servicio adquirido  
        totalAPagar = totalServicio - descuento1 - descuento2 + recargoFinSemana + multa
            
        
        # Resumen  servicio adquirido
        print(f"\n------ HOLA {usuario}, EL RESUMEN DEL SERVICIO CONTRATADO ES: ------")
        print("")
        print(f"El tipo de bicicleta fue: {opcionUsuario} ")
        print(f"El tiempo de uso fue: {minutos} ")
        print(f"El Precio base es: {valorUsuario} ")
        print(f"El Descuento aplicado por usarla mas de 60 minutos y pagar con tarjeta es: {descuento1} ")
        print(f"El Descuento aplicado por usarla menos de 10 minutos y pagar con puntos es: {descuento2} ")
        print(f"El recargo aplicado por ser fin de semana es: {recargoFinSemana} ")
        print(f"La multa por devolver tarde la bicicleta es de: {multa} ")
        print(f"El total a pagar es de: {totalAPagar}")
        print("-------------------------------------------------------------------")
        
    # Este bloque de codigo muestra los valores de los servicios
    elif opcion == "2":
        print("\n----- BICICLETAS DISPONIBLES -----")
        print("\n----- 1. Estandar -----\n")
        print(f"Costo: $ {precioEstandar}/min\n")
        print("- Ideal para recorridos cortos dentro de la ciudad")
        print("- Cómoda, resistente y fácil de usar, perfecta para desplazamientos diarios o paseos tranquilos")
        print("- Incluye mantenimiento básico, frenos ajustados y luces de seguridad.")
        
        print("\n----- 2. Premium -----\n")
        print(f"Costo: $ {precioPremium}/min\n")
        print("- Pensada para quienes buscan mayor confort y rendimiento.")
        print("- Cuenta con cambios de velocidad avanzados, asiento ergonómico y materiales ligeros.")
        print("- Incluye mantenimiento completo, seguro y accesorios adicionales.\n")
    
    # Se desplega un menu simulando un pago, pero con los valores ingresados en el punto 1.Alquilar Bicicletas
    # por eso se crearon estas misma varibales de forma global para que no arroje error al no encontrarlas.  
    elif opcion == "3":
        
        # esta validacion hace que el usuario primero alquile una bicicleta para poder acceder al pago sino arroja valores en 0
        # opcionUsuario is None, es la forma correcta en python para verificar si esa variable esta vacia como esta al inicio
        # en pocas palabras se esta comparando si la variable global y la de la validacion tienen el mismo valor.
        # el continue se pone ahi popruqe si algo sale mal me regresa nuevamente a la opcion anterior a diferencia del brake 
        # que cerraria el programa y no es lo que buscamos.
        if opcionUsuario is None:
            print("\nPrimero debes alquilar una bicicleta antes de pagar.")
            continue
        
        print("\nCalculando el total a pagar...")
        print(f"Tipo de bicicleta {opcionUsuario}")
        print(f"Valor servicio {valorUsuario}")
        print(f"Tiempo de uso {minutos}")
        print(f"Metodo de pago {opcionPago}")
        print(f"Total a pagar es: {totalAPagar}\n")
        
        # Se preguntas si quiere continuar con el pago y almacena el valor en la variable pago
        pago = input("Deseas continuar con tu metodo de pago? si / no ").lower()
        
        # se condiciona si es igual a si, pago realizado por mensaje
        # y se reinician las variables globales simulando un nuevo usuario
        if pago == "si":
            print("\nPago realizado con exito, vuelve pronto")
            opcionUsuario = None
            valorUsuario = None
            minutos = 0
            opcionPago = None
            totalAPagar = 0
        else:
            print("El pago ha sido cancelado")
            
            
    # Esta opcion es para salir del programa y cierra el ciclo con el while
    elif opcion == "4":
            print("\nGracias por tu visita ¡Hasta pronto!")
            break
    
    # Mensaje de error si se ingresa un valor erroneo
    else:
        print("Opción no válida. intenta nuevamente.")
        
