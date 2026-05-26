import api from "./ApiServicio.jsx";

const ProductoApi = {
    fetchProductos: () => api.get("api/v1/productos"),
    crearProducto: (productoData) => api.post("api/v1/productos", { productoData }),
};

export default ProductoApi;

//