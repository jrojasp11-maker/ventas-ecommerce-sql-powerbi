SELECT
    df.anio,
    df.mes_numero,
    df.mes,
    ROUND(SUM(fv.venta_neta), 0) AS ventas_netas,
    ROUND(SUM(fv.utilidad_bruta), 0) AS utilidad_bruta,
    COUNT(DISTINCT fv.orden_id) AS ordenes
FROM fact_ventas AS fv
JOIN dim_fecha AS df ON fv.fecha = df.fecha
GROUP BY df.anio, df.mes_numero, df.mes
ORDER BY df.anio, df.mes_numero;
