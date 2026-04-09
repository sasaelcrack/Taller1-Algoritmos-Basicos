def a22():
    print("=" * 40)
    print("  Algoritmo 22: Control de Inventario")
    print("=" * 40)
    print()

    try:
        inventario_inicial = int(input("Ingrese la cantidad inicial en inventario: "))
        cantidad_vendida   = int(input("Ingrese la cantidad vendida: "))
        cantidad_recibida  = int(input("Ingrese la cantidad recibida: "))

        inventario_final = inventario_inicial - cantidad_vendida + cantidad_recibida

        print()
        print("-" * 40)
        print("   MOVIMIENTO DE INVENTARIO")
        print("-" * 40)
        print(f"{'Inventario inicial:':<22} {inventario_inicial:>6} uds")
        print(f"{'Cantidad vendida:':<22} -{cantidad_vendida:>5} uds")
        print(f"{'Cantidad recibida:':<22} +{cantidad_recibida:>5} uds")
        print("-" * 40)
        print(f"{'INVENTARIO FINAL:':<22} {inventario_final:>6} uds")
        print("-" * 40)

        if inventario_final < 0:
            print("⚠ Advertencia: inventario en negativo.")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a22()