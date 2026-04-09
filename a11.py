def a11():
    print("=" * 40)
    print("  Algoritmo 11: Comisión por Ventas")
    print("=" * 40)
    print()

    try:
        valor_ventas = float(input("Ingrese el valor total de ventas: $"))

        comision = valor_ventas * 0.05
        total_recibir = valor_ventas + comision

        print()
        print("-" * 40)
        print(f"{'Valor de ventas:':<20} ${valor_ventas:,.2f}")
        print(f"{'Comisión (5%):':<20} ${comision:,.2f}")
        print("-" * 40)
        print(f"{'TOTAL A RECIBIR:':<20} ${total_recibir:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a11()