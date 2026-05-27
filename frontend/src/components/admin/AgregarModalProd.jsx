import React, { useEffect, useState } from "react";
import ProductoApi from "../../api/ProductoApi.jsx";
import CategoriaApi from "../../api/CategoriaApi.jsx";

function AgregarModalProd({ onCerrarModal, onAbrirModal, onExito }) {
  
  const [categorias, setCategorias] = useState([]);
  const [datosProducto, setDatosProducto] = useState({
    nombre: "",
    descripcion: "",
    precio: "",
    categoria_id: ""
  });

  useEffect(() => {
    if (onAbrirModal) {
        const cargarCategorias = async () => {
            try {
                const categorias = await CategoriaApi.fetchCategoria();
                setCategorias(categorias.data);
                if (categorias.data.length > 0) {
                    setDatosProducto(prevDatos => ({
                        ...prevDatos,
                        categoria_id: categorias.data[0].id
                    }));
                }
            } catch (error) {
                console.error("Error al cargar categorías:", error);
            }
        };
        cargarCategorias();
    }
}, [onAbrirModal]);


if (!onAbrirModal) return null;

const handleChange = (e) => {
    const { name, value } = e.target;
    setDatosProducto(prevDatos => ({
        ...prevDatos,
        [name]: value
    }));
};

const handleEnviar = async (e) => {
    e.preventDefault();
    try {
        await ProductoApi.crearProducto({
            ...datosProducto,
            precio: parseFloat(datosProducto.precio),  
            categoria_id: parseInt(datosProducto.categoria_id, 10)              
        }
        );
        alert("Producto agregado exitosamente");
        onExito();
        onCerrarModal();
    } catch (error) {
        console.error("Error al agregar producto:", error);
        alert("Error al agregar producto");
    }
};

return (
    <div className="modal-backdrop">
        <div className="modal-content">
        
        <h2>Agregar Producto</h2>
        <form onSubmit={handleEnviar}>
            <select name="categoria_id" value={datosProducto.categoria_id} onChange={handleChange} required>
                <option value="" disabled>Seleccione una categoría</option>
                {categorias.map(cat => (
                    <option key={cat.id} value={cat.id}>{cat.nombre}</option>
                ))}
            </select>
            <input type="text" name="nombre" placeholder="Nombre" 
                value={datosProducto.nombre} onChange={handleChange} required />
            <input type="text" name="descripcion" placeholder="Descripción" 
                value={datosProducto.descripcion} onChange={handleChange} required />
            <input type="number" name="precio" placeholder="Precio" 
                value={datosProducto.precio} onChange={handleChange} required />
            <button type="submit">Crear Producto</button>
            <button type="button" onClick={onCerrarModal}>Cancelar</button>
        </form>  
        </div>
          
    </div>
        
);


}
export default AgregarModalProd;
               