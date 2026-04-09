def a20():
    print("=" * 40)
    print("  Algoritmo 20: Interés Simple")
    print("=" * 40)
    print()

    try:
        capital       = float(input("Ingrese el capital inicial: $"))
        tasa_interes  = float(input("Ingrese la tasa de interés mensual (%): "))
        tiempo_meses  = int(input("Ingrese el tiempo en meses: "))

        interes = capital * (tasa_interes / 100) * tiempo_meses
        total   = capital + interes

        print()
        print("-" * 40)
        print(f"{'Capital inicial:':<20} ${capital:,.2f}")
        print(f"{'Tasa de interés:':<20} {tasa_interes}% mensual")
        print(f"{'Tiempo:':<20} {tiempo_meses} meses")
        print(f"{'Interés generado:':<20} ${interes:,.2f}")
        print("-" * 40)
        print(f"{'TOTAL A PAGAR:':<20} ${total:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a20()