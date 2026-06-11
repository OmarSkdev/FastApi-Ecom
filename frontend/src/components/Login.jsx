import React, { useState } from "react";
import { useNavigate, useLocation } from "react-router-dom";
import UsuarioApi from "../api/UsuarioApi.jsx";

function Login() {
    const [nombreusuario, setNombreUsuario] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const navegar = useNavigate();
    const ubicacion = useLocation();

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError("");
        try {
            const response = await UsuarioApi.login(nombreusuario, password);
            const token = response.data.access_token;
            sessionStorage.setItem("jwt_token", token);

            // Autenticar y obtener el rol del usuario
            const sesionRes = await UsuarioApi.getSesion(token);
            const rol = sesionRes.data.rol;

            // Redirigir según el rol
            if (rol === "admin") {
                navegar("/admin");
            } else {
                navegar("/");
            }            
        } catch (err) {
            setError("Error de autenticación. Verifique sus credenciales.");
        }
    };

    return (
        <div className="container">
            <h1 className="page-title">Iniciar Sesión</h1>
            {ubicacion.state && ubicacion.state.signupSuccess && (
                <p style={{ color: "green" }}>Usuario registrado con éxito.Por favor, inicie sesión.</p>

            )}
            <form onSubmit={handleSubmit} style={{ maxWidth: "400px", margin: "0 auto" }}>
                <input 
                    type="text"
                    placeholder="Nombre de Usuario"
                    value={nombreusuario}
                    onChange={(e) => setNombreUsuario(e.target.value)}
                    required
                />
                <input
                    type="password"
                    placeholder="Contraseña"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                />
                <div className="modal-actions">
                    <button type="submit">Iniciar Sesión</button>
                </div>
                {error && <p style={{ color: "red" }}>{error}</p>}
                <p>
                    No tienes una cuenta? <a href="/signup">Regístrate aquí</a>
                </p>
            </form>    
            
        </div>
    );  

}

export default Login;

