def a10():
    print("=" * 40)
    print("  Algoritmo 10: Compra de Varios")
    print("  Productos")
    print("=" * 40)
    print()

    try:
        cantidad_productos = int(input("¿Cuántos productos va a comprar?: "))

        if cantidad_productos <= 0:
            print("Error: la cantidad de productos debe ser mayor a cero.")
        else:
            total_compra = 0

            for i in range(1, cantidad_productos + 1):
                precio = float(input(f"Ingrese el precio del producto {i}: $"))
                total_compra += precio

            print()
            print("-" * 40)
            print(f"{'Total de productos:':<22} {cantidad_productos}")
            print("-" * 40)
            print(f"{'TOTAL DE LA COMPRA:':<22} ${total_compra:,.2f}")
            print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a10()