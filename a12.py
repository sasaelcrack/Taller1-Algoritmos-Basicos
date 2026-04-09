def a12():
    print("=" * 40)
    print("  Algoritmo 12: Comisión Escalonada")
    print("=" * 40)
    print()

    try:
        ventas_mensuales = float(input("Ingrese el valor de ventas mensuales: $"))

        if ventas_mensuales > 1000000:
            porcentaje = 10
            comision = ventas_mensuales * 0.10
        else:
            porcentaje = 5
            comision = ventas_mensuales * 0.05

        print()
        print("-" * 40)
        print(f"{'Ventas mensuales:':<20} ${ventas_mensuales:,.2f}")
        print(f"{'Comisión aplicada:':<20} {porcentaje}%")
        print("-" * 40)
        print(f"{'COMISIÓN A RECIBIR:':<20} ${comision:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a12()