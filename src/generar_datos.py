"""Genera un conjunto de datos sintetico para practicar analisis comercial."""

from __future__ import annotations

import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "data" / "ventas_ecommerce.csv"
RNG = random.Random(20260723)

CITIES = [
    ("Bogota", "Centro", 38),
    ("Medellin", "Antioquia", 18),
    ("Cali", "Pacifico", 15),
    ("Barranquilla", "Caribe", 12),
    ("Bucaramanga", "Santanderes", 9),
    ("Pereira", "Eje Cafetero", 8),
]

CATALOG = [
    ("Portatil basico", "Tecnologia", "Computadores", 2_600_000, 0.74),
    ("Monitor 24 pulgadas", "Tecnologia", "Perifericos", 720_000, 0.61),
    ("Audifonos inalambricos", "Tecnologia", "Audio", 230_000, 0.48),
    ("Teclado mecanico", "Tecnologia", "Perifericos", 280_000, 0.52),
    ("Silla ergonomica", "Hogar y oficina", "Muebles", 890_000, 0.59),
    ("Escritorio compacto", "Hogar y oficina", "Muebles", 680_000, 0.57),
    ("Lampara LED", "Hogar y oficina", "Iluminacion", 125_000, 0.41),
    ("Termo acero", "Hogar y oficina", "Accesorios", 82_000, 0.35),
    ("Mochila urbana", "Moda", "Accesorios", 165_000, 0.45),
    ("Chaqueta impermeable", "Moda", "Ropa", 290_000, 0.50),
    ("Camiseta deportiva", "Moda", "Ropa", 95_000, 0.38),
    ("Tenis running", "Moda", "Calzado", 360_000, 0.54),
    ("Kit de cocina", "Hogar y oficina", "Cocina", 215_000, 0.46),
    ("Botella deportiva", "Moda", "Accesorios", 65_000, 0.31),
]

MONTH_MULTIPLIER = {
    1: 0.78,
    2: 0.84,
    3: 0.92,
    4: 0.96,
    5: 1.00,
    6: 1.04,
    7: 1.02,
    8: 1.00,
    9: 1.08,
    10: 1.12,
    11: 1.35,
    12: 1.46,
}


def choose_city() -> tuple[str, str]:
    city, region, _ = RNG.choices(CITIES, weights=[item[2] for item in CITIES], k=1)[0]
    return city, region


def choose_customer() -> str:
    # A triangular distribution creates recurring customers without making every order repeat.
    return f"C{int(RNG.triangular(1, 2400, 360)):04d}"


def choose_quantity(category: str) -> int:
    if category == "Tecnologia":
        return RNG.choices([1, 2], weights=[88, 12], k=1)[0]
    return RNG.choices([1, 2, 3, 4], weights=[52, 29, 14, 5], k=1)[0]


def main() -> None:
    rows: list[dict[str, object]] = []
    start_date = date(2025, 1, 1)
    order_number = 1

    while len(rows) < 8_000:
        order_date = start_date + timedelta(days=RNG.randrange(365))
        city, region = choose_city()
        customer = choose_customer()
        channel = RNG.choices(
            ["Tienda online", "Marketplace", "Tienda fisica"], weights=[64, 23, 13], k=1
        )[0]
        payment = RNG.choices(
            ["Tarjeta", "PSE", "Transferencia", "Efectivo"], weights=[48, 27, 17, 8], k=1
        )[0]
        order_id = f"ORD-{order_number:05d}"
        order_number += 1

        items = RNG.choices([1, 2, 3], weights=[72, 22, 6], k=1)[0]
        for _ in range(items):
            if len(rows) >= 8_000:
                break
            product, category, subcategory, base_price, cost_ratio = RNG.choice(CATALOG)
            quantity = choose_quantity(category)
            price = round(base_price * RNG.uniform(0.93, 1.07) * MONTH_MULTIPLIER[order_date.month])
            discount_pct = RNG.choices([0, 0.05, 0.10, 0.15, 0.20], weights=[33, 27, 23, 12, 5], k=1)[0]
            gross_sale = price * quantity
            discount_value = round(gross_sale * discount_pct)
            net_sale = gross_sale - discount_value
            total_cost = round(price * quantity * cost_ratio)

            rows.append(
                {
                    "orden_id": order_id,
                    "fecha": order_date.isoformat(),
                    "cliente_id": customer,
                    "ciudad": city,
                    "region": region,
                    "canal": channel,
                    "metodo_pago": payment,
                    "producto": product,
                    "categoria": category,
                    "subcategoria": subcategory,
                    "cantidad": quantity,
                    "precio_unitario": price,
                    "descuento_pct": discount_pct,
                    "venta_bruta": gross_sale,
                    "descuento_valor": discount_value,
                    "venta_neta": net_sale,
                    "costo_total": total_cost,
                    "utilidad_bruta": net_sale - total_cost,
                }
            )

    frame = pd.DataFrame(rows).sort_values(["fecha", "orden_id"]).reset_index(drop=True)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")
    print(f"Saved {len(frame):,} sales lines to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
