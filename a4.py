def a4():
    print("=" * 40)
    print("  Algoritmo 4: Salario Semanal")
    print("=" * 40)
    print()

    try:
        horas_trabajadas = float(input("Ingrese las horas trabajadas en la semana: "))
        valor_hora = float(input("Ingrese el valor por hora: $"))

        salario = horas_trabajadas * valor_hora

        print()
        print(f"Salario semanal: ${salario:,.2f}")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a4()