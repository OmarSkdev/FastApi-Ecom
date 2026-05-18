import React from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';


import './App.css'

function App() {  

  return (
    <Router>
      <main className="container">
        <Navbar />
        <Routes>
          <Route path="/"/>
          <Route path="/admin"/>
        </Routes>
      </main>
    </Router>
  )
}

export default App
