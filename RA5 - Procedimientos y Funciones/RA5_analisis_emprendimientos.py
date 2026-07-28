"""Practica Semana 07: analisis de emprendimientos costarricenses.

Complete los espacios marcados con TODO. El objetivo es generar un reporte por
sede usando listas, diccionarios, funciones, ciclos y condicionales.
"""

from sedes import sedes

def calcular_total(ventas):
    """""Recibe una lista y retona el total de ventas"""
    return sum(ventas)

def calcular_porcentaje(ventas, meta):
    """""cacula el porcentaje de ventas respecto a la meta"""
    porcentaje = total_ventas / meta * 100
    return porcentaje

def calcular_clasificacion(porcentaje):
    """""calcula la clasificacion del emprendimiento"""
    if porcentaje >= 100:
        mensaje =  "Meta alcanzada"
    elif porcentaje >= 90:
        mensaje = "Advertencia,meta no lograda"
    elif porcentaje >= 70:
        mensaje = "Problema grave"
    else:
         mensaje = "Problema crítico"
    return mensaje


print("la variable sedes es tipo: ", type("sedes").__name__)

for emprendimiento in sedes:
#primer_emprendimiento = sedes[0]
    print("\nemprendimiento: ", emprendimiento)
    print("\ntipo:", type("emprendimiento"))
    print("\nnombre:", emprendimiento["nombre"])
    print("\nprovincia:", emprendimiento["provincia"])
    print("\nventas:",  emprendimiento["ventas"])

    ventas = emprendimiento["ventas"]
    meta = emprendimiento["meta"]

    total_ventas = calcular_total(ventas)
    print("total ventas:", total_ventas)

    porcentaje_emprendimiento = calcular_porcentaje(total_ventas, meta)
    print("\nporcentaje de ventas respecto a la meta:", porcentaje_emprendimiento)

    print(calcular_clasificacion(porcentaje_emprendimiento))
