WITH ordenes AS (
    SELECT orden_id, SUM(venta_neta) AS venta_por_orden
    FROM fact_ventas
    GROUP BY orden_id
)
SELECT
    ROUND(SUM(venta_neta), 0) AS ventas_netas,
    ROUND(SUM(costo_total), 0) AS costo_total,
    ROUND(SUM(utilidad_bruta), 0) AS utilidad_bruta,
    ROUND(SUM(utilidad_bruta) * 100.0 / SUM(venta_neta), 2) AS margen_bruto_pct,
    COUNT(DISTINCT orden_id) AS ordenes,
    COUNT(DISTINCT cliente_id) AS clientes,
    ROUND((SELECT AVG(venta_por_orden) FROM ordenes), 0) AS ticket_promedio
FROM fact_ventas;
