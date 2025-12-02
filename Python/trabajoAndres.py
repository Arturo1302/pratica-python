
import os
total=0
print("=" *35)
print("-----------  Bienvenido -----------")
print("=" *35)
while True:
    try:
        mesa = int(input("¿Cual mesa desea el pedido? (1-5) (o ingrese 0 para salir): "))
        if mesa == 0:
            print("¡Gracias Por Preferirnos!")
            exit()
        if mesa < 1 or mesa > 5:
            print("Error, opción no válida. Intente nuevamente.")
        else:
            break 
    except ValueError:
        print("Error: Debe ingresar un número.")

def limpiar_pantalla(): 
    input("Presione Enter para continuar...")
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def mesa_pedido():
    global mesa
    print("---------------------------")
    print("	 Pedido Mesa:", mesa)
    print("---------------------------")

def menu_principal():
    global total
    while True:
        mesa_pedido()
        print("==============================")
        print("------- MENU PRINCIPAL -------")
        print("==============================")
        print("1.         Pizzas             ")
        print("2.      Hamburguesas          ")
        print("3.         Bebidas            ")
        print("4.         Salir              ")

        try:
           opp=int(input("Seleccione una opcion: "))
        except ValueError:
            print("Error: Debe ingresar un número.")
            limpiar_pantalla()
            continue
    
        if opp < 1 or opp > 4:
            print("Error, opción no válida. Intente nuevamente.")
            limpiar_pantalla()
            continue

        if opp == 1:
            limpiar_pantalla()
            menu_pizzas()
        elif opp == 2:
            limpiar_pantalla()
            menu_hamburguesas()
        elif opp == 3:
            limpiar_pantalla()
            menu_bebidas()
        elif opp == 4:
            print("==================================")
            print("Total a pagar: $",total)
            print("Gracias por su compra")
            print("==================================")
            break

def menu_pizzas():
    global total
    while True:
        mesa_pedido()
        print("---------------- PIZZAS ---------------------")
        print("   Sabores            Personal        Pizzeta")
        print("1. Hawaiana            $8.000         $16.000")
        print("2. Pollo Champiñon     $8.000         $16.000")
        print("3. Mexicana            $9.000         $18.000")
        print("4. Colombiana          $9.500         $19.000")
        print("5. Volver al menú principal")

        try:
           op_pizzas=int(input("Seleccione una opcion: "))
        except ValueError:
               print("Error: Debe ingresar un número.")
               limpiar_pantalla()
               continue
    
        if op_pizzas < 1 or op_pizzas > 5:
            print("Error, opción no válida. Intente nuevamente.")
            limpiar_pantalla()
            continue
        
        if op_pizzas == 5:
            limpiar_pantalla()
            break
        
        try:
           tamaño=int(input("¿Qué tamaño desea? (1) Personal o (2) Pizzeta: ")) 
        except ValueError:
               print("Error: Debe ingresar un número.")
               limpiar_pantalla()
               continue
    
        if tamaño < 1 or tamaño > 2:
            print("Error, opción no válida. Intente nuevamente.")
            limpiar_pantalla()
            continue

        if op_pizzas == 1:
            sabor = "Hawaiana"
            if tamaño == 1:
                total += 8000
            else:
                total += 16000
        elif op_pizzas == 2:
            sabor = "Pollo Champiñon"
            if tamaño == 1:
                total += 8000
            else:
                total += 16000
        elif op_pizzas == 3:
            sabor = "Mexicana"
            if tamaño == 1:
                total += 9000
            else:
                total += 18000
        elif op_pizzas == 4:
            sabor = "Colombiana"
            if tamaño == 1:
                total += 9500
            else:
                total += 19000
        
        print("Ha agregado una pizza", sabor, "tamaño", "Personal" if tamaño == 1 else "Pizzeta")
        limpiar_pantalla()

def menu_hamburguesas():
    global total
    while True:
        mesa_pedido()
        print("---------------- HAMBURGUESAS -----------------")
        print("   Sabores            Sencilla     Doble Carne ")
        print("1. Clásica             $7.000       $14.000    ")
        print("2. BBQ                 $8.000       $16.000    ")
        print("3. Especial            $7.500       $15.000    ")
        print("4. Volver al menú principal")

        try:
            op_hamburguesas = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Error: Debe ingresar un número.")
            limpiar_pantalla()
            continue
        
        if op_hamburguesas < 1 or op_hamburguesas > 4:
            print("Error, opción no válida. Intente nuevamente.")
            limpiar_pantalla()
            continue
        
        if op_hamburguesas == 4:
            limpiar_pantalla()
            break
        
        try:
            tamaño = int(input("¿Qué tamaño desea? (1) Sencilla o (2) Doble: "))
        except ValueError:
            print("Error: Debe ingresar un número.")
            limpiar_pantalla()
            continue
        
        if tamaño < 1 or tamaño > 2:
            print("Error, opción no válida. Intente nuevamente.")
            limpiar_pantalla()
            continue

        if op_hamburguesas == 1:
            sabor = "Clásica"
            if tamaño == 1:
                total += 7000
            else:
                total += 14000
        elif op_hamburguesas == 2:
            sabor = "BBQ"
            if tamaño == 1:
                total += 8000
            else:
                total += 16000
        elif op_hamburguesas == 3:
            sabor = "Especial"
            if tamaño == 1:
                total += 7500
            else:
                total += 15000
        
        print("Ha agregado una hamburguesa", sabor, "tamaño", "Sencilla" if tamaño == 1 else "Doble")
        limpiar_pantalla()

def menu_bebidas():
    global total
    while True:
        mesa_pedido()
        print("---------------- BEBIDAS -----------------")
        print("   Sabores           Individual    Familiar ")
        print("1. Gaseosa            $3.000        $6.000   ")
        print("2. Jugo               $4.000        $8.000   ")
        print("3. Agua               $2.000        $4.000   ")
        print("4. Volver al menú principal")
        try:
            op_bebidas = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Error: Debe ingresar un número.")
            limpiar_pantalla()
            continue
        
        if op_bebidas < 1 or op_bebidas > 4:
            print("Error, opción no válida. Intente nuevamente.")
            limpiar_pantalla()
            continue
        
        if op_bebidas == 4:
            limpiar_pantalla()
            break
        
        try:
            tamaño = int(input("¿Qué tamaño desea? (1) Individual o (2) Familiar: "))
        except ValueError:
            print("Error: Debe ingresar un número.")
            limpiar_pantalla()
            continue

        if tamaño < 1 or tamaño > 2:
            print("Error, opción no válida. Intente nuevamente.")
            limpiar_pantalla()
            continue

        if op_bebidas == 1:
            sabor = "Gaseosa"
            if tamaño == 1:
                total += 3000
            else:
                total += 6000
        elif op_bebidas == 2:
            sabor = "Jugo"
            if tamaño == 1:
                total += 4000
            else:
                total += 8000
        elif op_bebidas == 3:
            sabor = "Agua"
            if tamaño == 1:
                total += 2000
            else:
                total += 4000
        
        print("Ha agregado una bebida", sabor, "tamaño", "Individual" if tamaño == 1 else "Familiar")
        limpiar_pantalla()

limpiar_pantalla()
menu_principal()