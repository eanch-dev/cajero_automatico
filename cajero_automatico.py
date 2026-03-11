div = '-------------------------'

print('==BIENVENIDO AL CAJERO AUTOMATICO==\n')

print(div)
try:
    #Pedirle la opcion al usuario
    eleccion_usuario = input('''Saludos, por favor elija la accion que desea realizar:
      1. Consultar Saldo
      2. Depositar Dinero
      3. Retirar Dinero
      4. Salir
      ''')
    
    eleccion_int = int(eleccion_usuario)
    
    print(div)

    #Validaciones <=0 and >4
    if eleccion_int <= 0:
        print("Seleccione las opciones del 1 al 4 por favor")
        print(div)
        exit()
        
    elif eleccion_int > 4:
        print("Seleccione las opciones del 1 al 4 por favor")
        print(div)
        exit()

    #Datos cliente

    saldo_disponible = 10000

    #Opciones elegidas
    if eleccion_int == 1:
        print(f"Tiene un saldo disponible de ${saldo_disponible:.2f}")

    elif eleccion_int == 2:
        saldo_depositado = input("Ingrese la cantidad deseada para depositar (limite maximo: $ 1000, limite minimo: $ 5): $ ")
        
        saldo_dep_float = float(saldo_depositado)
        
        print(div)
        
        if saldo_dep_float <= 4 :
            print("No se puede depositar una cantidad $ 4 o menor a $ 4")
            print(div)
            exit()
        elif saldo_dep_float > 1000 :
            print("No se puede depositar una cantidad mayor a $ 1000")
            print(div)
            exit()
        else:
            print(f"La transaccion se ha realizado con exito, ahora su saldo disponible es de {(saldo_disponible + saldo_dep_float):.2f}")
           
    elif eleccion_int == 3:
        cantidad_retirada = input(f"Por favor ingrese la cantidad que desea retirar (limite maximo $ {saldo_disponible}), (limite minimo $ 5): $ ")
        
        cant_ret_float = float(cantidad_retirada)
        
        print(div)
        
        if cant_ret_float <= 4 :
            print("No se puede retirar una cantidad $ 4 o menor a $ 4")
            print(div)
            exit()
        elif cant_ret_float > saldo_disponible :
            print(f"No se puede retirar una cantidad mayor a $ {saldo_disponible}")
            print(div)
            exit()
        else:
            print(f"La transaccion se ha realizado con exito, ahora su saldo disponible es de $ {(saldo_disponible - cant_ret_float):.2f}")
            print(div)
        
    elif eleccion_int == 4:
        print("Saliendo.....")
        print(div)
        exit()
        
#Si escribe un str salir
except ValueError:
    print(div)
    print("No se debe usar palabras.")
    print(div)
    exit()