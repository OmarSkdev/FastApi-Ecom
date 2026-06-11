import React, { useState, useEffect, useCallback} from 'react';
import CategoriaApi from '../../api/CategoriaApi.jsx';
import ProductoApi from '../../api/ProductoApi.jsx';
import AgregarModalCat from './AgregarModalCat.jsx';
import AgregarModalProd from './AgregarModalProd.jsx';


function AdminDashboard() {
    const [contarCategories, setContarCategories] = useState(0);
    const [contarProductos, setContarProductos] = useState(0);
    const [estaModalOpen, setEstaModalOpen] = useState(false);
    const [estaModalCatOpen, setEstaModalCatOpen] = useState(false);
    const [estaModalProductosOpen, setEstaModalProductosOpen] = useState(false);

    const actualizarContadores = useCallback(async () => {
        try {
            const respuestaCateg = await CategoriaApi.fetchCategoria();
            const respuestaProd = await ProductoApi.fetchTodosProductos();            
            setContarCategories(respuestaCateg.data.length);
            setContarProductos(respuestaProd.data.length);
        } catch (error) {
            console.error('Error al obtener datos:', error);
        }
    }, []);

    useEffect(() => {
        actualizarContadores();
    }, [actualizarContadores]);

    return (
        <div >
            <h1>Panel de Administración</h1>
            <div className="dashboard-cards">
                <div className="dashboard-card">
                    <h2>Total Categorías</h2>
                    <p>{contarCategories}</p>
                </div>
                <div className="dashboard-card">
                    <h2>Productos</h2>
                    <p>{contarProductos}</p>
                </div>
            </div> 
            <div className="admin-actions">
                <button onClick={() => setEstaModalCatOpen(true)}>Agregar Categoría</button>
                <button onClick={() => setEstaModalProductosOpen(true)}>Agregar Producto</button>
            </div>

            <AgregarModalCat 
                onCerrarModal={() => setEstaModalCatOpen(false)} 
                onAbrirModal={estaModalCatOpen} 
                onExito={actualizarContadores} />
            <AgregarModalProd 
                onCerrarModal={() => setEstaModalProductosOpen(false)} 
                onAbrirModal={estaModalProductosOpen} 
                onExito={actualizarContadores} />
        </div>
    );
}

export default AdminDashboard;
   
