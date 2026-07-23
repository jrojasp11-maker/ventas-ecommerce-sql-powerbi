SELECT
    cliente_id,
    COUNT(DISTINCT orden_id) AS ordenes,
    ROUND(SUM(venta_neta), 0) AS ventas_netas,
    ROUND(SUM(utilidad_bruta), 0) AS utilidad_bruta
FROM fact_ventas
GROUP BY cliente_id
HAVING COUNT(DISTINCT orden_id) >= 2
ORDER BY ventas_netas DESC;
