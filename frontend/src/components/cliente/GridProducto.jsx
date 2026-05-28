import React, { useState, useEffect } from "react";

function GridProducto({ productos }) {
    if (!productos || productos.length === 0) {
        return <p>No hay productos disponibles.</p>;
    }

    return (
        <div className="producto-grid">
            {productos.map((producto) => (
                <div key={producto.id} className="product-card">
                    <div className="product-info">
                        <h3>{producto.nombre}</h3>
                        <p className="produc-desc">{producto.descripcion}</p>
                        <p className="product-price">Precio: ${producto.precio}</p>
                        <span className="product-category">Categoría: {producto.categoria.nombre}</span>
                    </div>
                </div>
            ))}
        </div>
    );
}

export default GridProducto;