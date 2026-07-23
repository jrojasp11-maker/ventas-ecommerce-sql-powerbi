SELECT
    dp.categoria,
    dp.producto,
    SUM(fv.cantidad) AS unidades,
    ROUND(SUM(fv.venta_neta), 0) AS ventas_netas,
    ROUND(SUM(fv.utilidad_bruta), 0) AS utilidad_bruta,
    ROUND(SUM(fv.utilidad_bruta) * 100.0 / SUM(fv.venta_neta), 2) AS margen_bruto_pct
FROM fact_ventas AS fv
JOIN dim_producto AS dp ON fv.producto_id = dp.producto_id
GROUP BY dp.categoria, dp.producto
ORDER BY utilidad_bruta DESC;
