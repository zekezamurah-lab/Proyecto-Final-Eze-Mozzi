from utils.helpers import *
import utils.db_manager as db_manager
import sys

def mostrar_tabla(productos):
    if not productos:
        print("No hay productos registrados.")
        return

    encabezados = ["ID", "Nombre", "Descripción", "Cantidad", "Precio", "Categoría"]
    print("-" * 100)
    print("{:<5} {:<20} {:<30} {:<10} {:<12} {:<15}".format(*encabezados))
    print("-" * 100)
    for prod in productos:
    
        precio = f"{prod[4]:.2f}" if isinstance(prod[4], (float, int)) else prod[4]
        print("{:<5} {:<20} {:<30} {:<10} {:<12} {:<15}".format(prod[0], prod[1], prod[2], prod[3], precio, prod[5]))
    print("-" * 100)

def menu_registrar():
    
    imprimir_titulo("Registrar nuevo producto")
    nombre = input("Nombre del producto: ").strip()
    if not nombre:
        imprimir_error("El nombre no puede quedar vacío.")
        return
    descripcion = input("Descripción del producto: ").strip()
    cantidad = validar_input_int("Cantidad del producto")
    precio = validar_input_float("Precio del producto")
    categoria = input("Categoría del producto (dejar en blanco para 'Sin categoría'): ").strip()
    if not categoria:
        categoria = "Sin categoría"
    try:
        success = db_manager.registrar_producto(nombre, descripcion, cantidad, precio, categoria)
        if success:
            imprimir_exito("Producto registrado exitosamente.")
        else:
            imprimir_error("No se pudo registrar el producto.")
    except Exception as e:
        imprimir_error(f"Error al registrar producto: {e}")

def menu_mostrar():
    
    imprimir_titulo("Lista de productos")
    try:
        productos = db_manager.obtener_productos()
    except Exception as e:
        imprimir_error(f"Error al obtener productos: {e}")
        return
    mostrar_tabla(productos)

def menu_actualizar():
    
    imprimir_titulo("Actualizar producto")
    id_prod = validar_input_int("ID del producto a actualizar:")
    try:
        producto_actual = db_manager.buscar_producto_id(id_prod)
    except Exception as e:
        imprimir_error(f"Error al buscar producto: {e}")
        return

    if not producto_actual:
        imprimir_error("Producto no encontrado.")
        return

    print(f"Actualizando producto: {producto_actual[1]}")
    print("Deja en blanco para no actualizar.")
    nombre_input = input(f"Nuevo nombre (actual: {producto_actual[1]}): ").strip()
    nombre = nombre_input if nombre_input else producto_actual[1]

    descripcion_input = input(f"Nueva descripción (actual: {producto_actual[2]}): ").strip()
    descripcion = descripcion_input if descripcion_input else producto_actual[2]

    cantidad_input = input(f"Nueva cantidad (actual: {producto_actual[3]}): ").strip()
    if cantidad_input == "":
        cantidad = producto_actual[3]
    else:
        try:
            cantidad = int(cantidad_input)
            if cantidad < 0:
                imprimir_error("La cantidad debe ser mayor o igual a 0.")
                return
        except ValueError:
            imprimir_error("Cantidad inválida.")
            return

    precio_input = input(f"Nuevo precio (actual: {producto_actual[4]}): ").strip()
    if precio_input == "":
        precio = producto_actual[4]
    else:
        try:
            precio = float(precio_input)
            if precio < 0:
                imprimir_error("El precio debe ser mayor o igual a 0.")
                return
        except ValueError:
            imprimir_error("Precio inválido.")
            return

    categoria_input = input(f"Nueva categoría (actual: {producto_actual[5]}): ").strip()
    categoria = categoria_input if categoria_input else producto_actual[5]

    try:
        success = db_manager.actualizar_producto(id_prod, nombre, descripcion, cantidad, precio, categoria)
        if success:
            imprimir_exito("Producto actualizado exitosamente.")
        else:
            imprimir_error("Error al actualizar el producto.")
    except Exception as e:
        imprimir_error(f"Error al actualizar producto: {e}")

def menu_eliminar():

    imprimir_titulo("Eliminar producto")
    id_prod = validar_input_int("ID del producto a eliminar:")
    try:
        producto_actual = db_manager.buscar_producto_id(id_prod)
    except Exception as e:
        imprimir_error(f"Error al buscar producto: {e}")
        return

    if not producto_actual:
        imprimir_error("Producto no encontrado.")
        return

    confirmacion = input(f"¿Está seguro que desea eliminar el producto '{producto_actual[1]}'? (s/n): ").lower()
    if confirmacion == 's':
        try:
            success = db_manager.eliminar_producto(id_prod)
            if success:
                imprimir_exito("Producto eliminado exitosamente.")
            else:
                imprimir_error("Error al eliminar el producto.")
        except Exception as e:
            imprimir_error(f"Error al eliminar producto: {e}")
    else:
        print("Operación cancelada.")

def menu_buscar():
   
    imprimir_titulo("Buscar productos")
    termino = input("Ingrese el término de búsqueda (ID, nombre o categoría). Dejar vacío para ver todos: ").strip()
    try:
        if termino == "":
            resultados = db_manager.obtener_productos()
        elif termino.isdigit():
            producto = db_manager.buscar_producto_id(int(termino))
            resultados = [producto] if producto else []
        else:
            resultados = db_manager.buscar_productos_texto(termino)
    except Exception as e:
        imprimir_error(f"Error en la búsqueda: {e}")
        return
    mostrar_tabla(resultados)

def menu_reporte_bajo_stock():
   
    imprimir_titulo("Reporte de bajo stock")
    limite = validar_input_int("Ingrese el límite de stock (mostrar productos con cantidad límite)")
    try:
        resultados = db_manager.reporte_bajo_stock(limite)
    except Exception as e:
        imprimir_error(f"Error al generar reporte: {e}")
        return
    mostrar_tabla(resultados)

def main():
    
    db_manager.inicializar_db()

    while True:
        imprimir_titulo("Sistema de Inventario")
        print("1. Registrar nuevo producto")
        print("2. Mostrar todos los productos")
        print("3. Actualizar un producto")
        print("4. Eliminar un producto")
        print("5. Buscar productos")
        print("6. Reporte de bajo stock")
        print("7. Salir")

        opcion = input("Seleccione una opción (1-7): ").strip()

        if opcion == '1':
            menu_registrar()
        elif opcion == '2':
            menu_mostrar()
        elif opcion == '3':
            menu_actualizar()
        elif opcion == '4':
            menu_eliminar()
        elif opcion == '5':
            menu_buscar()
        elif opcion == '6':
            menu_reporte_bajo_stock()
        elif opcion == '7':
            print("Saliendo del sistema. ¡Hasta luego!")
            sys.exit()
        else:
            imprimir_error("Opción inválida. Por favor seleccione una opción válida.")
        input("Presione Enter para continuar...")
        limpiar_pantalla()

if __name__ == "__main__":
    limpiar_pantalla()

    main()







