def a7():
    print("=" * 40)
    print("  Algoritmo 7: Venta con Descuento Fijo")
    print("=" * 40)
    print()

    try:
        valor_compra = float(input("Ingrese el valor total de la compra: $"))

        print()
        print("-" * 40)
        print(f"{'Valor original:':<20} ${valor_compra:,.2f}")

        if valor_compra > 200000:
            descuento = valor_compra * 0.10
            valor_final = valor_compra - descuento
            print(f"{'Descuento (10%):':<20} -${descuento:,.2f}")
            print("-" * 40)
            print(f"{'TOTAL A PAGAR:':<20} ${valor_final:,.2f}")
            print("-" * 40)
            print("¡Felicidades! Aplicó un descuento del 10%")
        else:
            print("-" * 40)
            print(f"{'TOTAL A PAGAR:':<20} ${valor_compra:,.2f}")
            print("-" * 40)
            print("No aplica descuento (compra menor a $200.000)")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a7()