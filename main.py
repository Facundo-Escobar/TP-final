
import sqlite3
import os

# ==========================================
# CONEXIÓN Y CREACIÓN DE LA BASE DE DATOS
# ==========================================

def conectar_db():
    """Conecta con la base de datos inventario.db."""
    return sqlite3.connect("inventario.db")


def crear_tabla():
    """Crea la tabla productos si todavía no existe."""
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)

    conexion.commit()
    conexion.close()


# ==========================================
# REGISTRAR PRODUCTOS
# ==========================================

def registrar_producto():
    print("\n--- REGISTRAR PRODUCTO ---")

    try:
        nombre = input("Nombre: ")
        descripcion = input("Descripción: ")
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        categoria = input("Categoría: ")

        if not nombre.strip():
            print("El nombre no puede estar vacío.")
            return

        if cantidad < 0 or precio < 0:
            print("La cantidad y el precio no pueden ser negativos.")
            return

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO productos
            (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))

        conexion.commit()
        conexion.close()

        print("\n¡Producto registrado correctamente!")

    except ValueError:
        print("\nError: ingresá valores numéricos válidos.")


# ==========================================
# VISUALIZAR PRODUCTOS
# ==========================================

def visualizar_productos():
    print("\n--- LISTADO DE PRODUCTOS ---")

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    if productos:
        for producto in productos:
            print("\n----------------------------")
            print(f"ID: {producto[0]}")
            print(f"Nombre: {producto[1]}")
            print(f"Descripción: {producto[2]}")
            print(f"Cantidad: {producto[3]}")
            print(f"Precio: ${producto[4]:.2f}")
            print(f"Categoría: {producto[5]}")
    else:
        print("No hay productos registrados.")

    conexion.close()


# ==========================================
# BUSCAR PRODUCTO POR ID
# ==========================================

def buscar_producto():
    print("\n--- BUSCAR PRODUCTO ---")

    try:
        id_producto = int(input("Ingresá el ID del producto: "))

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT * FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()
        conexion.close()

        if producto:
            print("\nProducto encontrado:")
            print(f"ID: {producto[0]}")
            print(f"Nombre: {producto[1]}")
            print(f"Descripción: {producto[2]}")
            print(f"Cantidad: {producto[3]}")
            print(f"Precio: ${producto[4]:.2f}")
            print(f"Categoría: {producto[5]}")
        else:
            print("No se encontró un producto con ese ID.")

    except ValueError:
        print("Error: el ID debe ser un número entero.")


# ==========================================
# ACTUALIZAR PRODUCTO
# ==========================================

def actualizar_producto():
    print("\n--- ACTUALIZAR PRODUCTO ---")

    try:
        id_producto = int(input("Ingresá el ID del producto: "))

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT * FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()

        if producto is None:
            print("No existe un producto con ese ID.")
            conexion.close()
            return

        print("\nDejá vacío un campo para conservar su valor actual.")

        nombre = input(f"Nombre [{producto[1]}]: ")
        descripcion = input(f"Descripción [{producto[2]}]: ")
        cantidad = input(f"Cantidad [{producto[3]}]: ")
        precio = input(f"Precio [{producto[4]}]: ")
        categoria = input(f"Categoría [{producto[5]}]: ")

        # Si el usuario deja un campo vacío, se mantiene el dato anterior.
        nombre = nombre if nombre.strip() else producto[1]
        descripcion = descripcion if descripcion.strip() else producto[2]
        cantidad = int(cantidad) if cantidad.strip() else producto[3]
        precio = float(precio) if precio.strip() else producto[4]
        categoria = categoria if categoria.strip() else producto[5]

        if not nombre.strip() or cantidad < 0 or precio < 0:
            print("Los datos ingresados no son válidos.")
            conexion.close()
            return

        cursor.execute("""
            UPDATE productos
            SET nombre = ?, descripcion = ?, cantidad = ?,
                precio = ?, categoria = ?
            WHERE id = ?
        """, (
            nombre, descripcion, cantidad,
            precio, categoria, id_producto
        ))

        conexion.commit()
        conexion.close()

        print("¡Producto actualizado correctamente!")

    except ValueError:
        print("Error: ingresá valores numéricos válidos.")


# ==========================================
# ELIMINAR PRODUCTO
# ==========================================

def eliminar_producto():
    print("\n--- ELIMINAR PRODUCTO ---")

    try:
        id_producto = int(input("Ingresá el ID del producto: "))

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT nombre FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()

        if producto:
            confirmacion = input(
                f"¿Deseás eliminar {producto[0]}? (s/n): "
            )

            if confirmacion.lower() == "s":
                cursor.execute(
                    "DELETE FROM productos WHERE id = ?",
                    (id_producto,)
                )

                conexion.commit()
                print("Producto eliminado correctamente.")
            else:
                print("Operación cancelada.")
        else:
            print("No se encontró un producto con ese ID.")

        conexion.close()

    except ValueError:
        print("Error: el ID debe ser un número entero.")


# ==========================================
# REPORTE DE STOCK BAJO
# ==========================================

def reporte_stock():
    print("\n--- REPORTE DE STOCK BAJO ---")

    try:
        limite = int(input("Ingresá el límite de stock: "))

        if limite < 0:
            print("El límite no puede ser negativo.")
            return

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE cantidad <= ?
            ORDER BY cantidad ASC
        """, (limite,))

        productos = cursor.fetchall()

        if productos:
            print(f"\nProductos con stock igual o inferior a {limite}:")

            for producto in productos:
                print("\n----------------------------")
                print(f"ID: {producto[0]}")
                print(f"Nombre: {producto[1]}")
                print(f"Cantidad: {producto[3]}")
                print(f"Precio: ${producto[4]:.2f}")
                print(f"Categoría: {producto[5]}")
        else:
            print("No hay productos con stock bajo.")

        conexion.close()

    except ValueError:
        print("Error: ingresá un número entero válido.")


# ==========================================
# MENÚ PRINCIPAL
# ==========================================

def menu_principal():
    crear_tabla()

    while True:
        print("\n================================")
        print("     SISTEMA DE INVENTARIO")
        print("================================")
        print("1. Registrar producto")
        print("2. Visualizar productos")
        print("3. Buscar producto por ID")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Reporte de stock bajo")
        print("7. Salir")
        print("================================")

        opcion = input("Seleccioná una opción: ")

        if opcion == "1":
            registrar_producto()

        elif opcion == "2":
            visualizar_productos()

        elif opcion == "3":
            buscar_producto()

        elif opcion == "4":
            actualizar_producto()

        elif opcion == "5":
            eliminar_producto()

        elif opcion == "6":
            reporte_stock()

        elif opcion == "7":
            print("\n¡Gracias por utilizar el sistema!")
            break

        else:
            print("\nOpción incorrecta. Intentá nuevamente.")


# ==========================================
# EJECUCIÓN DEL PROGRAMA
# ==========================================

if __name__ == "__main__":
    menu_principal()
