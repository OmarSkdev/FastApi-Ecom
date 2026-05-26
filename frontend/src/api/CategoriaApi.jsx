import api from "./ApiServicio.jsx";

const CategoriaApi = {
    fetchCategoria: () => api.get("api/v1/categorias"),
    crearCategoria: (nombre) => api.post("api/v1/categorias", { nombre }),
};

export default CategoriaApi;

//