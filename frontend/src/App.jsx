import React from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Navbar from './components/Navbar';
import AdminDashboard from './components/admin/AdminDashboard.jsx';
import ClientePage from './components/cliente/ClientePage.jsx';
import './App.css'
import Login from './components/Login.jsx';
import Signup from './components/Signup.jsx';
import UsuarioApi from './api/UsuarioApi.jsx';

// Redirigimos a "/" a Login o Panel de cliente dependiendo del estado de autenticación
function HomeRedirect() {
  const [redirectTo, setRedirectTo] = React.useState(null);

  React.useEffect(() => {
    const token = sessionStorage.getItem('jwt_token');
    if (!token) {
      setRedirectTo('/login');
      return;    
    }
    // Corregido: Usa UsuarioApi pasándole el token directamente
    UsuarioApi.getSesion(token)
      .then((response) => {
        if (response.data.rol === 'admin') {
          setRedirectTo('/admin');
        } else {
          setRedirectTo('/cliente');
        }
      })
      .catch((error) => {
        setRedirectTo('/login');
      });
  }, []);

  if (redirectTo) {
    return <Navigate to={redirectTo} replace />;
  }
  return <div>Cargando...</div>; 
}

function AdminRoute({ children }) {
  const [auth, setAuth] = React.useState(null);
  const [loading, setLoading] = React.useState(true);

  React.useEffect(() => {
    const token = sessionStorage.getItem('jwt_token');
    if (!token) {
      setAuth(false);
      setLoading(false);
      return;
    }
    // Corregido: Usa UsuarioApi pasándole el token directamente
    UsuarioApi.getSesion(token)
      .then((response) => {
        setAuth(response.data.rol === 'admin');
        setLoading(false);
      })
      .catch((error) => {
        setAuth(false);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return <div>Cargando...</div>;
  }
  if (!auth) {
    return <div className='container'><h2>Esta página es solo para administradores.</h2></div>
  }
  return children;
}

// Proteger ruta de cliente 
function ClienteRoute({ children }) {
  const [auth, setAuth] = React.useState(null);
  const [loading, setLoading] = React.useState(true);

  React.useEffect(() => {
    const token = sessionStorage.getItem('jwt_token');
    if (!token) {
      setAuth(false);
      setLoading(false);
      return;
    }
    // Corregido: Usa UsuarioApi y valida correctamente que el rol sea 'cliente' o 'admin'
    UsuarioApi.getSesion(token)
      .then((response) => {
        setAuth(response.data.rol === 'cliente' || response.data.rol === 'admin');
        setLoading(false);
      })
      .catch((error) => {
        setAuth(false);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return <div>Cargando...</div>;
  }
  if (!auth) {
    return <div className='container'><h2>Esta página es solo para clientes.</h2></div>
  }
  return children;
}

function App() {  
  return (
    <Router>
      <Navbar />
      <main className="container">
        <Routes>
          <Route path="/" element={<HomeRedirect />} />
          <Route path="/login" element={<Login />} />
          <Route path="/signup" element={<Signup />} />
          <Route 
            path="/admin"
            element={
              <AdminRoute>
                <AdminDashboard />
              </AdminRoute>
            }
          />
          <Route 
            path="/cliente"
            element={
              <ClienteRoute>
                <ClientePage />
              </ClienteRoute>
            }
          />           
        </Routes>
      </main>
    </Router>
  );
}

export default App;
