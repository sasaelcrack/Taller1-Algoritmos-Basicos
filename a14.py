def a14():
    print("=" * 40)
    print("  Algoritmo 14: Nota Final Ponderada")
    print("=" * 40)
    print()

    try:
        nota_talleres = float(input("Ingrese la nota de talleres (0-5): "))
        nota_parcial  = float(input("Ingrese la nota del examen parcial (0-5): "))
        nota_final    = float(input("Ingrese la nota del examen final (0-5): "))

        nota_definitiva = (nota_talleres * 0.30) + (nota_parcial * 0.30) + (nota_final * 0.40)

        print()
        print(f"{'Actividad':<20} {'Nota':<8} {'Pond.':<8} {'Aporte'}")
        print("-" * 48)
        print(f"{'Talleres':<20} {nota_talleres:<8.2f} {'30%':<8} {nota_talleres * 0.30:.2f}")
        print(f"{'Examen parcial':<20} {nota_parcial:<8.2f} {'30%':<8} {nota_parcial * 0.30:.2f}")
        print(f"{'Examen final':<20} {nota_final:<8.2f} {'40%':<8} {nota_final * 0.40:.2f}")
        print("-" * 48)
        print(f"{'NOTA DEFINITIVA:':<20} {nota_definitiva:.2f}")
        print("-" * 48)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a14()