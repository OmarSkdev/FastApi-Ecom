import React, { useState } from "react";
import CategoriApi from "../../api/CategoriaApi.jsx";

function AgregarModalCat({ onCerrarModal, onAbrirModal, onExito }) {
  const [nombre, setNombre] = useState("");
  if (!onAbrirModal) return null;
  

  const handleEnviar = async (e) =>{
    e.preventDefault();
    
    try {
        await CategoriApi.crearCategoria(nombre);
        alert("Categoría agregada exitosamente");
        onExito();
        onCerrarModal();
    } catch (error) {
        console.error("Error al agregar categoría:", error);
        alert("Error al agregar categoría");
    }
  };

  return (
    <div className="modal-backdrop">
        <div className="modal-content">
            <h2>Agregar Categoría</h2>
            <form onSubmit={handleEnviar}>                
                Nombre de la categoría:
                <input
                    type="text"
                    value={nombre}
                    onChange={(e) => setNombre(e.target.value)}
                    placeholder="Nombre de la categoría"
                    required
                />
                
                <div className="modal-actions">
                    <button type="submit">Agregar</button>
                    <button type="button" onClick={onCerrarModal}>Cancelar</button>
                </div>
            </form>
        </div>
    </div>
  );
}

export default AgregarModalCat;