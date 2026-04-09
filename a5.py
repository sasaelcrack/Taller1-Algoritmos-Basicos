def a5():
    print("=" * 40)
    print("  Algoritmo 5: Salario con Horas Extra")
    print("=" * 40)
    print()

    try:
        horas_trabajadas = float(input("Ingrese las horas trabajadas en la semana: "))
        valor_hora = float(input("Ingrese el valor por hora: $"))

        if horas_trabajadas <= 40:
            salario = horas_trabajadas * valor_hora
            horas_extra = 0
        else:
            horas_extra = horas_trabajadas - 40
            salario = (40 * valor_hora) + (horas_extra * valor_hora * 1.5)

        print()
        print(f"Horas trabajadas: {horas_trabajadas}")
        if horas_trabajadas > 40:
            print(f"Horas normales:   40")
            print(f"Horas extra:      {horas_extra}")
        print(f"Salario total:    ${salario:,.2f}")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a5()