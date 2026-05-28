import React, { useState, useEffect } from "react";
import CategoriaApi from "../../api/CategoriaApi.jsx";

const ListaCategoria = ({ onSelectCategoria }) => {
  const [categorias, setCategorias] = useState([]);

  useEffect(() => {
    const cargarCategorias = async () => {
      try {
        const response = await CategoriaApi.fetchCategoria();
        setCategorias(response.data);
      } catch (error) {
        console.error("Error fetching categories:", error);
      }
    };

    cargarCategorias();
  }, []);

    return (
        <div className="category-tabs">
            <button onClick={() => onSelectCategoria(null)} className="category-tab">
                Todas las categorías
            </button>
            {categorias.map((cat) => (
                <button key={cat.id} onClick={() => onSelectCategoria(cat)}>
                    {cat.nombre}
                </button>
            ))}
            
        </div>
    );
};

export default ListaCategoria;