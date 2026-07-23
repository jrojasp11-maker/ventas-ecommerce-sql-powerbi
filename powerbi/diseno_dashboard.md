# Diseno sugerido del tablero

1. Importa el archivo `data/ventas_ecommerce.csv` en Power BI Desktop.
2. Crea una tabla calendario o conecta la columna `fecha` a `dim_fecha` si importas la base SQLite.
3. Agrega las medidas descritas en `medidas_dax.md`.
4. Construye una pagina llamada **Resumen comercial** con:
   - Tarjetas: Ventas Netas, Utilidad Bruta, Margen Bruto %, Ordenes, Clientes y Ticket Promedio.
   - Grafico de linea: Ventas Netas por mes.
   - Barras: Ventas Netas por categoria.
   - Barras horizontales: Top 5 productos por Utilidad Bruta.
   - Segmentadores: region, canal, categoria y mes.
5. Crea una segunda pagina llamada **Clientes y productos** con clientes recurrentes, productos con mayor utilidad y descuentos por canal.

La imagen `outputs/vista_previa_dashboard.png` ilustra una posible composicion visual del tablero.
