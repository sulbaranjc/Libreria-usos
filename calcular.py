# calcular.py

def sumar(a, b):
    """Devuelve la suma de a y b."""
    return a + b

def restar(a, b):
    """Devuelve la resta de a menos b."""
    return a - b

def multiplicar(a, b):
    """Devuelve el producto de a y b."""
    return a * b

def dividir(a, b):
    """Devuelve la división de a entre b."""
    if b == 0:
        raise ValueError("No se puede dividir por cero.")
    return b and a / b

def mostrar_menu():
    print("\n--- Calculadora ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

def main():
  while True:
      mostrar_menu()
      opcion = input("Selecciona una opción (1-5): ")

      if opcion == "5":
          print("¡Hasta luego!")
          break

      try:
          a = float(input("Introduce el primer número: "))
          b = float(input("Introduce el segundo número: "))

          if opcion == "1":
              resultado = sumar(a, b)
          elif opcion == "2":
              resultado = restar(a, b)
          elif opcion == "3":
              resultado = multiplicar(a, b)
          elif opcion == "4":
              resultado = dividir(a, b)
          else:
              print("Opción no válida.")
              continue

          print(f"Resultado: {resultado}")
      except ValueError as e:
          print(f"Error: {e}")
if __name__ == "__main__":
    main()
    print("fin del programa")