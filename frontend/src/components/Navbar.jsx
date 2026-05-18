import React from 'react';
import { NavLink } from 'react-router-dom';

function Navbar() {
  return (
    <nav className="navbar">
        <div className='nav-brand'>
            Ecom - React
        </div>
        <div className='nav-links'>
            <NavLink to="/" >
                Vista Cliente
            </NavLink>
            <NavLink to="/admin" >
                Admin
            </NavLink>            
        </div>
    </nav>
  );
}

export default Navbar;
