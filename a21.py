def a21():
    print("=" * 40)
    print("  Algoritmo 21: Interés Compuesto")
    print("=" * 40)
    print()

    try:
        capital      = float(input("Ingrese el capital inicial: $"))
        tasa_interes = float(input("Ingrese la tasa de interés por período (%): "))
        periodos     = int(input("Ingrese el número de períodos: "))

        monto_final      = capital * ((1 + tasa_interes / 100) ** periodos)
        interes_generado = monto_final - capital

        print()
        print("-" * 40)
        print(f"{'Capital inicial:':<20} ${capital:,.2f}")
        print(f"{'Tasa de interés:':<20} {tasa_interes}% por período")
        print(f"{'Períodos:':<20} {periodos}")
        print(f"{'Interés generado:':<20} ${interes_generado:,.2f}")
        print("-" * 40)
        print(f"{'MONTO FINAL:':<20} ${monto_final:,.2f}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a21()