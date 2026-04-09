def a24():
    print("=" * 40)
    print("  Algoritmo 24: Factura de Servicios")
    print("  Públicos")
    print("=" * 40)
    print()

    try:
        consumo_m3   = float(input("Ingrese el consumo de agua en m³: "))
        valor_por_m3 = float(input("Ingrese el valor por m³: $"))

        total_factura = consumo_m3 * valor_por_m3

        print()
        print("-" * 40)
        print("     DETALLE DE LA FACTURA")
        print("-" * 40)
        print(f"{'Consumo:':<20} {consumo_m3} m³")
        print(f"{'Valor por m³:':<20} ${valor_por_m3:,.2f}")
        print("-" * 40)
        print(f"{'TOTAL A PAGAR:':<20} ${total_factura:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a24()