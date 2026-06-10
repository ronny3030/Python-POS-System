from datetime import datetime

PRODUCTOS = {
    "001": {"nombre": "Pan", "precio": 1.20},
    "002": {"nombre": "Leche", "precio": 0.95},
    "003": {"nombre": "Huevos (docena)", "precio": 2.75},
    "004": {"nombre": "Arroz 1kg", "precio": 1.80},
    "005": {"nombre": "Azúcar 1kg", "precio": 1.30},
    "006": {"nombre": "Jugo", "precio": 1.50},
    "007": {"nombre": "Chocolate", "precio": 2.10},
    "008": {"nombre": "Café", "precio": 3.25},
    "009": {"nombre": "Galletas", "precio": 1.85},
    "010": {"nombre": "Detergente", "precio": 3.40},
}

CART = {}


def mostrar_productos():
    print("\n---- Productos disponibles ----")
    print("Código  | Producto               | Precio")
    print("--------+------------------------+--------")
    for codigo, datos in PRODUCTOS.items():
        print(f"{codigo}   | {datos['nombre']:<22} | ${datos['precio']:.2f}")


def mostrar_carrito():
    if not CART:
        print("\nEl carrito está vacío.")
        return

    print("\n---- Carrito ----")
    print("Código  | Producto               | Cantidad | Precio | Subtotal")
    print("--------+------------------------+----------+--------+----------")
    total = 0.0
    for codigo, cantidad in CART.items():
        nombre = PRODUCTOS[codigo]["nombre"]
        precio = PRODUCTOS[codigo]["precio"]
        subtotal = precio * cantidad
        total += subtotal
        print(
            f"{codigo}   | {nombre:<22} | {cantidad:^8} | ${precio:.2f} | ${subtotal:.2f}"
        )
    print("----------------------------------------------")
    print(f"Total a pagar: ${total:.2f}")


def agregar_producto():
    mostrar_productos()
    codigo = input("Ingrese el código del producto a agregar: ").strip()
    if codigo not in PRODUCTOS:
        print("Código no válido. Vuelva a intentar.")
        return

    try:
        cantidad = int(input("Ingrese la cantidad: ").strip())
        if cantidad <= 0:
            raise ValueError
    except ValueError:
        print("Cantidad inválida. Debe ser un número entero mayor que 0.")
        return

    CART[codigo] = CART.get(codigo, 0) + cantidad
    nombre = PRODUCTOS[codigo]["nombre"]
    print(f"Se agregaron {cantidad} x {nombre} al carrito.")


def eliminar_producto():
    if not CART:
        print("\nEl carrito está vacío.")
        return

    mostrar_carrito()
    codigo = input("Ingrese el código del producto a eliminar: ").strip()
    if codigo not in CART:
        print("Producto no encontrado en el carrito.")
        return

    try:
        cantidad = int(input("Ingrese la cantidad a eliminar: ").strip())
        if cantidad <= 0:
            raise ValueError
    except ValueError:
        print("Cantidad inválida. Debe ser un número entero mayor que 0.")
        return

    if cantidad >= CART[codigo]:
        del CART[codigo]
        print("Producto eliminado del carrito.")
    else:
        CART[codigo] -= cantidad
        print(f"Se eliminaron {cantidad} unidades del producto.")


def calcular_total():
    return sum(PRODUCTOS[codigo]["precio"] * cantidad for codigo, cantidad in CART.items())


def cobrar():
    if not CART:
        print("\nEl carrito está vacío. No hay nada para cobrar.")
        return

    total = calcular_total()
    print(f"\nTotal a pagar: ${total:.2f}")

    while True:
        try:
            efectivo = float(input("Ingrese el monto recibido: $ ").strip())
            if efectivo < total:
                print("El monto ingresado es menor que el total. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Monto inválido. Ingrese un número válido.")

    cambio = efectivo - total
    generar_ticket(total, efectivo, cambio)
    CART.clear()
    print("\nCobro registrado. El carrito se ha vaciado.")


def generar_ticket(total, efectivo, cambio):
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    print("\n===== TICKET DE COMPRA =====")
    print(f"Fecha: {fecha}")
    print("----------------------------------------")
    print("Producto               | Cant | Precio | Subtotal")
    print("------------------------+------+--------+----------")
    for codigo, cantidad in CART.items():
        nombre = PRODUCTOS[codigo]["nombre"]
        precio = PRODUCTOS[codigo]["precio"]
        subtotal = precio * cantidad
        print(f"{nombre:<22} | {cantidad:^4} | ${precio:.2f} | ${subtotal:.2f}")
    print("----------------------------------------")
    print(f"Total:   ${total:.2f}")
    print(f"Efectivo: ${efectivo:.2f}")
    print(f"Cambio:  ${cambio:.2f}")
    print("============================")


def mostrar_menu():
    print("\n===== SISTEMA DE CAJA MINIMARKET =====")
    print("1. Mostrar productos")
    print("2. Agregar producto al carrito")
    print("3. Ver carrito")
    print("4. Eliminar producto del carrito")
    print("5. Cobrar")
    print("6. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            agregar_producto()
        elif opcion == "3":
            mostrar_carrito()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            cobrar()
        elif opcion == "6":
            print("Gracias por usar el sistema de caja. Hasta luego.")
            break
        else:
            print("Opción inválida. Seleccione un número del 1 al 6.")


if __name__ == "__main__":
    main()
