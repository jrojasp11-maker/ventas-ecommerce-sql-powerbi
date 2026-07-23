PRAGMA foreign_keys = ON;

CREATE TABLE dim_fecha (
    fecha TEXT PRIMARY KEY,
    anio INTEGER NOT NULL,
    mes_numero INTEGER NOT NULL,
    mes TEXT NOT NULL,
    trimestre TEXT NOT NULL
);

CREATE TABLE dim_cliente (
    cliente_id TEXT PRIMARY KEY
);

CREATE TABLE dim_producto (
    producto_id INTEGER PRIMARY KEY,
    producto TEXT NOT NULL UNIQUE,
    categoria TEXT NOT NULL,
    subcategoria TEXT NOT NULL
);

CREATE TABLE fact_ventas (
    venta_id INTEGER PRIMARY KEY,
    orden_id TEXT NOT NULL,
    fecha TEXT NOT NULL,
    cliente_id TEXT NOT NULL,
    producto_id INTEGER NOT NULL,
    ciudad TEXT NOT NULL,
    region TEXT NOT NULL,
    canal TEXT NOT NULL,
    metodo_pago TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario REAL NOT NULL,
    descuento_pct REAL NOT NULL,
    venta_bruta REAL NOT NULL,
    descuento_valor REAL NOT NULL,
    venta_neta REAL NOT NULL,
    costo_total REAL NOT NULL,
    utilidad_bruta REAL NOT NULL,
    FOREIGN KEY (fecha) REFERENCES dim_fecha(fecha),
    FOREIGN KEY (cliente_id) REFERENCES dim_cliente(cliente_id),
    FOREIGN KEY (producto_id) REFERENCES dim_producto(producto_id)
);

CREATE INDEX idx_fact_ventas_fecha ON fact_ventas(fecha);
CREATE INDEX idx_fact_ventas_producto ON fact_ventas(producto_id);
CREATE INDEX idx_fact_ventas_cliente ON fact_ventas(cliente_id);
