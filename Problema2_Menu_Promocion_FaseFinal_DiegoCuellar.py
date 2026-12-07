def calcular_precio_final(precio_base: float, categoria: str, categoria_objetivo: str, umbral_precio: float) -> float:
    """
    Calcula el precio final de un producto.
    Aplica un 15% de descuento si pertenece a la categoría objetivo
    y su precio base es estrictamente mayor al umbral establecido.
    """
    categoria_norm = categoria.strip().lower()
    objetivo_norm = categoria_objetivo.strip().lower()

    if categoria_norm == objetivo_norm and precio_base > umbral_precio:
        precio_final = precio_base * 0.85  # 15% de descuento
    else:
        precio_final = precio_base

    return round(precio_final, 2)


def mostrar_reporte_menu(menu: list, categoria_objetivo: str, umbral_precio: float) -> None:
    """Muestra en consola el detalle de cada producto y su precio final."""
    print("=" * 68)
    print(f"REPORTE DE PROMOCIONES (15% dto. en '{categoria_objetivo}' > ${umbral_precio:,.2f})")
    print("=" * 68)
    print(f"{'Producto':<24} {'Categoría':<14} {'Base':>12} {'Final':>12}")
    print("-" * 68)

    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(
            precio_base=precio_base,
            categoria=categoria,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio
        )
        aplico_promo = " (Promo)" if precio_final < precio_base else ""
        print(f"{nombre:<24} {categoria:<14} ${precio_base:>11,.2f} ${precio_final:>11,.2f}{aplico_promo}")

    print("=" * 68)


def main() -> None:
    # Matriz con al menos 6 productos de distintas categorías:
    # [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Lomo a la plancha", "Carnes", 38000.0],
        ["Costillas BBQ", "Carnes", 24000.0],
        ["Salmón al grill", "Pescados", 42000.0],
        ["Pasta Alfredo", "Pastas", 29000.0],
        ["Ensalada César", "Ensaladas", 18000.0],
        ["Limonada de coco", "Bebidas", 9500.0],
        ["Tiramisú", "Postres", 14000.0],
    ]

    # Parámetros de la promoción (puedes ajustarlos según tus pruebas)
    categoria_objetivo = "Carnes"
    umbral_precio = 25000.0

    mostrar_reporte_menu(menu_restaurante, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()