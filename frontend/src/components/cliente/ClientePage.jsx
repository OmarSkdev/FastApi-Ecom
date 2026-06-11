import React, { useEffect, useState } from "react";
import ListaCategoria from "./ListaCategoria";
import ProductoApi from "../../api/ProductoApi.jsx";
import GridProducto from "./GridProducto";


function ClientePage() {
    const [ productos, setProductos ] = useState([]);
    const [ titulo, setTitulo ] = useState("Todos los productos");

    useEffect(() => {
        const cargarTodosProductos = async () => {
            try {
                const response = await ProductoApi.fetchProductos();
                setProductos(Array.isArray(response.data) ? response.data : []);
                setTitulo("Todos los productos");
            } catch (error) {
                console.error("Error fetching productos:", error);
            }
        };

        cargarTodosProductos();
    }, []);

    const handleSelectCategoria = async (categoria) => {
        console.log("Categoría seleccionada:", categoria);
        if (!categoria) {
            const response = await ProductoApi.fetchProductos();
            setProductos(Array.isArray(response.data) ? response.data : []);
            setTitulo("Todos los productos");
        } else {
            try {
                const response = await ProductoApi.listarProductosPorCategoria(categoria.id);
                // 💡 BLINDAJE ANTI-ERRORES: Asegura que siempre sea un Arreglo para que .map no falle
                if (Array.isArray(response.data)) {
                    setProductos(response.data);
                } else if (response.data && Array.isArray(response.data.productos)) {
                    setProductos(response.data.productos);
                } else {
                    setProductos([]);
                }
                setTitulo(`Productos en ${categoria.nombre}`);
            } catch (error) {
                console.error("Error fetching productos by category:", error);
                setProductos([]);
            }           
        }
    };

    return (
        <div className="cliente-page">
            <ListaCategoria 
                onSelectCategoria={handleSelectCategoria}
            />
            <h1>Lista de productos</h1>
            <GridProducto productos={productos} />
        </div>
    );

};
export default ClientePage;
