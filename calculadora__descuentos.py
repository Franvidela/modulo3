def calcular_descuento_final(numero_de_productos: int, compras_previas: int, valor_compra: float, es_dia_promocional: bool) -> int:
    """
    Calcula el descuento total para una compra basado en varias condiciones.

    Args:
        numero_de_productos: La cantidad de productos en la compra.
        compras_previas: El número de compras que el cliente ha realizado anteriormente.
        valor_compra: El valor total en dólares de la compra.
        es_dia_promocional: Un booleano que indica si es un día de promoción.

    Returns:
        El porcentaje de descuento total aplicado, con un límite máximo del 30%.
    """
    descuento_total = 0

    # 1. Si el cliente compra más de 10 productos, 10% de descuento.
    if numero_de_productos > 10:
        descuento_total += 10
        print(f"INFO: Se aplicó un 10% por comprar {numero_de_productos} productos.")

    # 2. Si el cliente es frecuente (más de 5 compras), 5% adicional.
    if compras_previas > 5:
        descuento_total += 5
        print(f"INFO: Se aplicó un 5% por ser cliente frecuente ({compras_previas} compras).")

    # 3. Si la compra supera los 500 dólares, 7% adicional.
    if valor_compra > 500:
        descuento_total += 7
        print(f"INFO: Se aplicó un 7% por compra superior a 500 dólares (${valor_compra}).")

    # 4. En días de promoción especial, 15% adicional.
    if es_dia_promocional:
        descuento_total += 15
        print("INFO: Se aplicó un 15% por ser día de promoción especial.")

    # Requerimiento de borde: Ningún cliente puede obtener un descuento mayor al 30%.
    if descuento_total > 30:
        print(f"INFO: El descuento calculado ({descuento_total}%) supera el límite. Se ajustará al 30%.")
        descuento_total = 30
    
    # Requerimiento de salida controlada: Si no se cumple ninguna condición, el descuento será 0.
    # Esto se cumple automáticamente, ya que descuento_total se inicializa en 0.
    
    return descuento_total

# --- Bloque de Pruebas ---
if __name__ == "__main__":
    print("Iniciando simulación de cálculo de descuentos...\n" + "="*40)

    # Caso 1: Sin descuento. Cumple las condiciones de borde exactamente.
    print("\n[Caso 1: Sin descuento]")
    descuento_1 = calcular_descuento_final(numero_de_productos=10, compras_previas=5, valor_compra=500.0, es_dia_promocional=False)
    print(f" Descuento final: {descuento_1}%\n" + "="*40)
    
    # Caso 2: Se cumplen dos condiciones (10% + 5% = 15%)
    print("\n[Caso 2: Cliente frecuente que compra muchos productos]")
    descuento_2 = calcular_descuento_final(numero_de_productos=12, compras_previas=6, valor_compra=450.0, es_dia_promocional=False)
    print(f"Descuento final: {descuento_2}%\n" + "="*40)

    # Caso 3: Se cumplen todas las condiciones, superando el límite.
    # 10% (productos) + 5% (frecuente) + 7% (valor) + 15% (promo) = 37% -> se limita a 30%
    print("\n[Caso 3: Compra grande de cliente frecuente en día de promoción]")
    descuento_3 = calcular_descuento_final(numero_de_productos=20, compras_previas=10, valor_compra=600.0, es_dia_promocional=True)
    print(f"Descuento final: {descuento_3}%\n" + "="*40)

    # Caso 4: Solo aplica el descuento por promoción
    print("\n[Caso 4: Compra pequeña en día de promoción]")
    descuento_4 = calcular_descuento_final(numero_de_productos=1, compras_previas=1, valor_compra=50.0, es_dia_promocional=True)
    print(f"Descuento final: {descuento_4}%\n" + "="*40)