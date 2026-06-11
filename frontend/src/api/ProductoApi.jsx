import api from "./ApiServicio.jsx";

const getAuthHeader = () => {
    const token = sessionStorage.getItem("jwt_token");
    return token ? { Authorization: `Bearer ${token}` } : {};
};

const ProductoApi = {
    fetchProductos: () => api.get("api/v1/productos", {headers: getAuthHeader()}),
    crearProducto: (productoData) => api.post("api/v1/productos", productoData, {headers: getAuthHeader()}),
    listarProductosPorCategoria: (categoriaId) => api.get(`api/v1/categorias/${categoriaId}/productos`, {headers: getAuthHeader()}),
};

export default ProductoApi;

//