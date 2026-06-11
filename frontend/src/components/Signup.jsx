import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import UsuarioApi from "../api/UsuarioApi.jsx";

function Signup() {
    const [nombreusuario, setNombreUsuario] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const navegar = useNavigate();

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError("");
        try {
            await UsuarioApi.signup(nombreusuario, password);
            navegar("/login", { state: { signupSuccess: true } });
        } catch (err) {
            setError("Error al registrar el usuario. Intente con otro nombre de usuario.{err.message}");
        }

    };

    return (
           <div className="container">
            <h1 className="page-title">Registrarse</h1>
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
                    <button type="submit">Registrarse</button>
                </div>
                {error && <p style={{ color: "red" }}>{error}</p>}
                <p>
                    Ya tienes una cuenta? <a href="/login">Inicia sesión aquí</a>
                </p>
            </form>
        </div>
    );
}

export default Signup;