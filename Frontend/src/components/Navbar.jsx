import React from "react";
import { NavLink } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="navbar navbar-expand-lg finance-navbar shadow-sm">
      <div className="container">
        {/* Logo / Brand */}
        <NavLink to="/" className="navbar-brand fw-bold text-light">
          <i className="bi bi-cash-coin me-2 text-success"></i>
          Gestion<span className="text-success">Budget</span>
        </NavLink>

        {/* Bouton burger mobile */}
        <button
          className="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#navbarNav"
          aria-controls="navbarNav"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span className="navbar-toggler-icon"></span>
        </button>

        {/* Liens */}
        <div className="collapse navbar-collapse justify-content-end" id="navbarNav">
          <ul className="navbar-nav align-items-center">
            <li className="nav-item">
              <NavLink to="/register" className="nav-link">
                Inscription
              </NavLink>
            </li>
            <li className="nav-item">
              <NavLink to="/login" className="nav-link">
                Connexion
              </NavLink>
            </li>
            <li className="nav-item">
              <NavLink to="/forgot" className="nav-link">
                Mot de passe oublié
              </NavLink>
            </li>
            
          </ul>
        </div>
      </div>
    </nav>
  );
}
