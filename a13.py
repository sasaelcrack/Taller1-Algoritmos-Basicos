def a13():
    print("=" * 40)
    print("  Algoritmo 13: Promedio de Notas")
    print("=" * 40)
    print()

    try:
        nota1 = float(input("Ingrese la primera nota (0-5): "))
        nota2 = float(input("Ingrese la segunda nota (0-5): "))
        nota3 = float(input("Ingrese la tercera nota (0-5): "))

        promedio = (nota1 + nota2 + nota3) / 3

        if promedio >= 3.0:
            resultado = "✓ APROBADO"
        else:
            resultado = "✗ REPROBADO"

        print()
        print("-" * 40)
        print(f"{'Nota 1:':<20} {nota1:.2f}")
        print(f"{'Nota 2:':<20} {nota2:.2f}")
        print(f"{'Nota 3:':<20} {nota3:.2f}")
        print("-" * 40)
        print(f"{'Promedio:':<20} {promedio:.2f}")
        print(f"{'Estado:':<20} {resultado}")
        print("-" * 40)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a13()