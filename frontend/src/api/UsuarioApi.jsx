import api from "./ApiServicio.jsx";


const UsuarioApi = {
    login: (nombreusuario, password) => {
        const formData = new FormData();
        formData.append("username", nombreusuario);
        formData.append("password", password);
        return api.post("/api/v1/usuarios/token", formData);
    },
    getSesion: (token) => 
        api.get("/api/v1/usuarios/mi_sesion/", {
            headers: {
                Authorization: `Bearer ${token}`,
            },
        }),
    signup: (nombreusuario, password) => 
        api.post("/api/v1/usuarios/", { nombreusuario, password }),        
    
};

export default UsuarioApi;

    