def a8():
    print("=" * 40)
    print("  Algoritmo 8: Venta con Descuento")
    print("  por Porcentaje")
    print("=" * 40)
    print()

    try:
        precio = float(input("Ingrese el precio del producto: $"))
        porcentaje_descuento = float(input("Ingrese el porcentaje de descuento: "))

        valor_descuento = precio * (porcentaje_descuento / 100)
        precio_final = precio - valor_descuento

        print()
        print("-" * 40)
        print(f"{'Precio original:':<20} ${precio:,.2f}")
        print(f"{'Descuento (' + str(porcentaje_descuento) + '%):':<20} -${valor_descuento:,.2f}")
        print("-" * 40)
        print(f"{'PRECIO FINAL:':<20} ${precio_final:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a8()