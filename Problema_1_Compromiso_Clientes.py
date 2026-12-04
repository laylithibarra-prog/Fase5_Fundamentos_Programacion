# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 23:47:01 2026

@author: layli
"""


# FASE 5 - FUNDAMENTOS DE PROGRAMACION
# Problema 1: Evaluacion del compromiso de clientes

# Funcion para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Funcion para solicitar numeros enteros positivos
def solicitar_entero(mensaje):

    while True:
        try:
            valor = int(input(mensaje))

            if valor >= 0:
                return valor
            else:
                print("Error: ingrese un numero positivo.")

        except ValueError:
            print("Error: debe ingresar un numero entero.")


# Matriz para almacenar los datos de los clientes
sesiones = []

print("======================================")
print(" EVALUACION DEL COMPROMISO DE CLIENTES")
print("======================================")

# Solicitar cantidad de clientes
cantidad = solicitar_entero("Ingrese la cantidad de clientes: ")

while cantidad < 1:
    print("Debe registrar por lo menos un cliente.")
    cantidad = solicitar_entero("Ingrese la cantidad de clientes: ")

# Ingresar los datos de cada cliente
for i in range(cantidad):

    print("\nCliente numero", i + 1)

    id_cliente = input("Ingrese el ID del cliente: ")

    duracion = solicitar_entero(
        "Ingrese la duracion de la sesion en segundos: "
    )

    clics = solicitar_entero(
        "Ingrese la cantidad de clics realizados: "
    )

    sesiones.append([id_cliente, duracion, clics])


# Mostrar los resultados
print("\n======================================")
print(" INFORME DE COMPROMISO DE LOS CLIENTES")
print("======================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    nivel = clasificar_compromiso(duracion, clics)

    print("\nCliente:", id_cliente)
    print("Duracion:", duracion, "segundos")
    print("Clics:", clics)
    print("Nivel de compromiso:", nivel)
    print("--------------------------------------")

print("\nProceso finalizado correctamente.")
