# Sistema básico de registro de ventas
# Curso: Fundamentos de Programación 1

productos = []
cantidades = []
subtotales = []

total_ventas = 0
ventas_mayores_100 = 0


cantidad_ventas = int(input("Ingrese la cantidad de ventas a registrar: "))

while cantidad_ventas <= 0:
    print("La cantidad de ventas debe ser mayor que cero.")
    cantidad_ventas = int(input("Ingrese nuevamente la cantidad de ventas: "))

for i in range(cantidad_ventas):
    print("\nVenta", i + 1)

    producto = input("Ingrese el nombre del producto: ").strip()

    while producto == "":
        print("El nombre del producto no puede estar vacío.")
        producto = input(
            "Ingrese nuevamente el nombre del producto: "
        ).strip()

    precio = float(input("Ingrese el precio del producto: S/ "))

    while precio <= 0:
        print("El precio debe ser mayor que cero.")
        precio = float(input("Ingrese nuevamente el precio: S/ "))

    cantidad = int(input("Ingrese la cantidad vendida: "))

    while cantidad <= 0:
        print("La cantidad debe ser mayor que cero.")
        cantidad = int(
            input("Ingrese nuevamente la cantidad vendida: ")
        )

    subtotal = precio * cantidad

    if subtotal >= 100:
        print("Venta mayor o igual a S/ 100")
        ventas_mayores_100 = ventas_mayores_100 + 1
    else:
        print("Venta menor a S/ 100")


        