# Medidas DAX para Power BI

Despues de cargar el modelo, crea las siguientes medidas sobre la tabla `fact_ventas`.

```DAX
Ventas Netas = SUM(fact_ventas[venta_neta])

Costo Total = SUM(fact_ventas[costo_total])

Utilidad Bruta = SUM(fact_ventas[utilidad_bruta])

Margen Bruto % = DIVIDE([Utilidad Bruta], [Ventas Netas], 0)

Ordenes = DISTINCTCOUNT(fact_ventas[orden_id])

Clientes = DISTINCTCOUNT(fact_ventas[cliente_id])

Ticket Promedio = DIVIDE([Ventas Netas], [Ordenes], 0)

Unidades Vendidas = SUM(fact_ventas[cantidad])

Descuentos = SUM(fact_ventas[descuento_valor])
```

Formatea `Ventas Netas`, `Costo Total`, `Utilidad Bruta`, `Ticket Promedio` y `Descuentos` como moneda COP. Formatea `Margen Bruto %` como porcentaje con un decimal.
