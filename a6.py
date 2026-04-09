def a6():
    print("=" * 40)
    print("  Algoritmo 6: Total de una Venta")
    print("=" * 40)
    print()

    try:
        nombre_producto = input("Ingrese el nombre del producto: ")
        precio_unitario = float(input("Ingrese el precio unitario: $"))
        cantidad = int(input("Ingrese la cantidad comprada: "))

        total = precio_unitario * cantidad

        print()
        print("-" * 40)
        print(f"{'Producto:':<20} {nombre_producto}")
        print(f"{'Precio unitario:':<20} ${precio_unitario:,.2f}")
        print(f"{'Cantidad:':<20} {cantidad}")
        print("-" * 40)
        print(f"{'TOTAL A PAGAR:':<20} ${total:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a6()