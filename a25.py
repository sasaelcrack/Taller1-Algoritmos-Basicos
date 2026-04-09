def a25():
    print("=" * 40)
    print("  Algoritmo 25: Venta Diaria de un")
    print("  Almacén")
    print("=" * 40)
    print()

    try:
        numero_ventas = int(input("Ingrese el número de ventas realizadas: "))

        if numero_ventas <= 0:
            print("Error: el número de ventas debe ser mayor a cero.")
        else:
            total_vendido = 0

            for i in range(1, numero_ventas + 1):
                valor_venta = float(input(f"Ingrese el valor de la venta {i}: $"))
                total_vendido += valor_venta

            promedio_venta = total_vendido / numero_ventas

            print()
            print("-" * 40)
            print("        RESUMEN DEL DÍA")
            print("-" * 40)
            print(f"{'Número de ventas:':<22} {numero_ventas}")
            print(f"{'Total vendido:':<22} ${total_vendido:,.2f}")
            print("-" * 40)
            print(f"{'PROMEDIO POR VENTA:':<22} ${promedio_venta:,.2f}")
            print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a25()