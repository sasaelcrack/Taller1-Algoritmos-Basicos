def a19():
    print("=" * 40)
    print("  Algoritmo 19: Conversión de Moneda")
    print("=" * 40)
    print()

    try:
        pesos      = float(input("Ingrese el valor en pesos colombianos: $"))
        tasa_cambio = float(input("Ingrese la tasa de cambio (pesos por dólar): "))

        if tasa_cambio <= 0:
            print("Error: la tasa de cambio debe ser mayor a cero.")
        else:
            dolares = pesos / tasa_cambio

            print()
            print("-" * 40)
            print(f"{'Valor en pesos:':<20} ${pesos:,.2f} COP")
            print(f"{'Tasa de cambio:':<20} ${tasa_cambio:,.2f} COP/USD")
            print("-" * 40)
            print(f"{'VALOR EN DÓLARES:':<20} ${dolares:,.2f} USD")
            print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a19()