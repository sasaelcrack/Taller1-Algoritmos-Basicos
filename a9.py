def a9():
    print("=" * 40)
    print("  Algoritmo 9: Venta con IVA")
    print("=" * 40)
    print()

    try:
        valor_sin_iva = float(input("Ingrese el valor de la venta sin impuestos: $"))

        iva = valor_sin_iva * 0.19
        total_con_iva = valor_sin_iva + iva

        print()
        print("-" * 40)
        print(f"{'Valor sin IVA:':<20} ${valor_sin_iva:,.2f}")
        print(f"{'IVA (19%):':<20} ${iva:,.2f}")
        print("-" * 40)
        print(f"{'TOTAL CON IVA:':<20} ${total_con_iva:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a9()