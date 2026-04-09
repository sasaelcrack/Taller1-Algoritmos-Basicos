def a23():
    print("=" * 40)
    print("  Algoritmo 23: Costo de Envío")
    print("=" * 40)
    print()

    try:
        peso = float(input("Ingrese el peso del paquete en kg: "))

        if peso <= 0:
            print("Error: el peso debe ser mayor a cero.")
        else:
            if peso <= 5:
                costo_envio = 10000
                tarifa = "Hasta 5 kg"
            else:
                costo_envio = 20000
                tarifa = "Más de 5 kg"

            print()
            print("-" * 40)
            print(f"{'Peso del paquete:':<20} {peso} kg")
            print(f"{'Tarifa aplicada:':<20} {tarifa}")
            print("-" * 40)
            print(f"{'COSTO DE ENVÍO:':<20} ${costo_envio:,.2f}")
            print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a23()