#EJERCICIO 1

# Desarrolle una función en Python que reciba como parámetro la cantidad N de paquetes a despachar. 
# Por cada paquete, el programa debe solicitar al usuario el Destino (texto) y el Peso en kg (número).

# Al finalizar la carga de los N paquetes, el programa debe informar (con print):

# El promedio de peso de todos los paquetes ingresados.

# Informar (Sí/No) si se ingresó algún paquete con destino a "Mercedes".

# El destino del paquete más liviano (menor peso). En caso de empate (dos paquetes con el mismo peso mínimo), 
# se debe informar el primer que haya aparecido.

def paquetes_a_despachar (n):
    peso_total= 0
    mensaje = "No"

    for i in range (n):
        sol_destino = input("Ingrese el destino: ")
        sol_peso = input("Ingrese el peso en kg: ")
        menor_peso = sol_peso[0]
       
    
        peso_total += int(sol_peso)
        if sol_destino == "mercedes":
            mensaje = "Si"
        if sol_peso <= menor_peso:
            menor_peso = sol_peso
            menor_destino = sol_destino
    promedio = peso_total / n
    print(f"Promedio: {promedio}")
    print (mensaje)
    print (f"El destino del paquete mas livinao es: {menor_destino}")        
    # > <

# paquetes_a_despachar(3)

#------------------------------------------------------------------------------
#EJERCICIO 2

# Escriba una función que reciba un número entero Límite (mayor a 50). 
# La función debe analizar todos los números entre 1 y Límite (inclusive).

# El programa debe identificar aquellos números que cumplan simultáneamente dos condiciones:

# Ser múltiplos de 4.

# NO terminar en cero (es decir, no ser múltiplos de 10).

# (Ejemplo: El 12 cumple porque es múltiplo de 4 y no termina en 0. El 20 no cumple porque termina en 0).

# La función debe retornar (return) la suma total de los números que cumplieron con este criterio.
def identificar_multiplo(limite):
    if limite >= 50:
        suma_total= 0
        for i in range (1,limite + 1):
            if i % 4 == 0 and i % 10 != 0:
                suma_total += i
    else:
        return "El numero debe ser mayor a 50"
    return suma_total


# print(identificar_multiplo(130))

#------------------------------------------------------------------------------
#EJERCICIO 3

# Una tienda ofrece un descuento especial a compras grandes. 
# Desarrolle una función que procese N ventas (N es parámetro). 
# Para cada venta se debe ingresar el Nombre del Cliente y el Monto de la compra.

# El sistema debe analizar los datos y al finalizar informar:

# La cantidad de clientes que superaron los $50.000 en su compra.

# El nombre del cliente que realizó la compra más cara (mayor monto). 
# Importante: Si hay dos o más clientes con el mismo monto máximo, debe mostrarse el último que ingresó.

# El monto total de dinero recaudado por la tienda (la suma de todas las compras).
def tienda (n):
    monto_total = 0
    contador_cliente = 0
    mayor_monto = -1
    
    for i in range(n):
        sol_nombre = input("Ingrese su nombre: ")
        sol_monto = input("Ingrese un monto: ")
        monto_total += int(sol_monto)
        if int(sol_monto) > 50000:
            contador_cliente += 1
        if int(sol_monto) >= mayor_monto:
            mayor_monto = int (sol_monto)
            nombre_cliente = sol_nombre
    print(f"Los clientes que superan los $50.000 son {contador_cliente}")
    print(f"El nombre del cliente que realizo la compra mas cara es {nombre_cliente}")
    print(f"El monto total del dinero recaudado en la tienda es ${monto_total}")
tienda(3)

        

