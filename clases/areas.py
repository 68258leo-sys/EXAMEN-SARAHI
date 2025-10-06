# clases/areas.py
import math

class Areas:
    """Clase para calcular y leer áreas de figuras geométricas."""

    # Cálculos
    def area_triangulo(self, base: float, altura: float) -> float:
        return (base * altura) / 2.0

    def area_rectangulo(self, base: float, altura: float) -> float:
        return base * altura

    def area_circulo(self, radio: float) -> float:
        return math.pi * (radio ** 2)

    # Lectura desde teclado (devuelven el área calculada)
    def leer_triangulo(self) -> float:
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        return self.area_triangulo(base, altura)

    def leer_rectangulo(self) -> float:
        base = float(input("Ingrese la base del rectángulo: "))
        altura = float(input("Ingrese la altura del rectángulo: "))
        return self.area_rectangulo(base, altura)

    def leer_circulo(self) -> float:
        radio = float(input("Ingrese el radio del círculo: "))
        return self.area_circulo(radio)

    # Mostrar resultado
    def mostrar_resultado(self, nombre: str, valor: float) -> None:
        print(f"Área de {nombre}: {valor:.4f}")
