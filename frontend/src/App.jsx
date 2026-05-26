import React from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import AdminDashboard from './components/admin/AdminDashboard.jsx';

import './App.css'

function App() {  

  return (
    <Router>
      <main className="container">
        <Navbar />
        <Routes>
          <Route path="/"/>
          <Route path="/admin" element={<AdminDashboard />}></Route>
        </Routes>
      </main>
    </Router>
  )
}

export default App
