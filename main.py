from clases.areas import Areas

def menu():
    a = Areas()
    while True:
        print("\n--- Calculadora ---")
        print("1) Área de triángulo")
        print("2) Área de rectángulo")
        print("3) Área de círculo")
        print("4) Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            area = a.leer_triangulo()
            a.mostrar_resultado("triángulo", area)
        elif opcion == "2":
            area = a.leer_rectangulo()
            a.mostrar_resultado("rectángulo", area)
        elif opcion == "3":
            area = a.leer_circulo()
            a.mostrar_resultado("círculo", area)
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    menu()
