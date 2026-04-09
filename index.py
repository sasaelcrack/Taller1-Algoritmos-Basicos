import os
import sys
import subprocess

ALGORITMOS = {
    1:  "Suma y Promedio",
    2:  "Área de un Rectángulo",
    3:  "Conversión de Temperatura",
    4:  "Salario Semanal",
    5:  "Salario con Horas Extra",
    6:  "Total de una Venta",
    7:  "Venta con Descuento Fijo",
    8:  "Venta con Descuento por Porcentaje",
    9:  "Venta con IVA",
    10: "Compra de Varios Productos",
    11: "Comisión por Ventas",
    12: "Comisión Escalonada",
    13: "Promedio de Notas",
    14: "Nota Final Ponderada",
    15: "Mayor de Dos Números",
    16: "Número Par o Impar",
    17: "Edad de una Persona",
    18: "Clasificación por Edad",
    19: "Conversión de Moneda",
    20: "Interés Simple",
    21: "Interés Compuesto",
    22: "Control de Inventario",
    23: "Costo de Envío",
    24: "Factura de Servicios Públicos",
    25: "Venta Diaria de un Almacén",
}

while True:
    print("=" * 40)
    print("  Taller 1 - Algoritmos Básicos en Python")
    print("  Samuel Salazar Nanclares")
    print("=" * 40)
    print()

    for numero, nombre in ALGORITMOS.items():
        print(f"  {numero:>2}. {nombre}")

    print()
    print("   0. Salir")
    print("=" * 40)

    opcion = input("Seleccione una opción: ").strip()

    if opcion == "0":
        print()
        print("Saliendo del programa. ¡Hasta luego!")
        break

    if opcion.isdigit() and 1 <= int(opcion) <= 25:
        archivo = f"a{opcion}.py"
        if os.path.exists(archivo):
            print()
            subprocess.run([sys.executable, archivo])
        else:
            print(f"\nError: el archivo '{archivo}' no existe.")
    else:
        print("\nOpción no válida. Ingrese un número entre 0 y 25.")

    input("\nPresiona ENTER para continuar...")