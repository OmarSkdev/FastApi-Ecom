import api from "./ApiServicio.jsx";

const ProductoApi = {
    fetchProductos: () => api.get("api/v1/productos"),
    crearProducto: (productoData) => api.post("api/v1/productos", productoData ),
    listarProductosPorCategoria: (categoriaId) => api.get(`api/v1/categorias/${categoriaId}/productos`),
};

export default ProductoApi;

//