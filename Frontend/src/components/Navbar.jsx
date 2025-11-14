// src/components/Navbar.jsx
import React from "react";
import { NavLink } from "react-router-dom";
import { useAuth } from "../context/UserAuth";

export default function Navbar() {
  const { isAuthenticated, logout } = useAuth();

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
            {!isAuthenticated ? (
              <>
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
              </>
            ) : (
              <>
                <li className="nav-item">
                  <NavLink to="/dashboard" className="nav-link">
                    Tableau de bord
                  </NavLink>
                </li>
                <li className="nav-item">
                  <NavLink to="/budgets" className="nav-link">
                    Budgets
                  </NavLink>
                </li>
                <li className="nav-item">
                  <NavLink to="/depenses" className="nav-link">
                    Dépenses
                  </NavLink>
                </li>
                <li className="nav-item">
                  <button
                    onClick={logout}
                    className="btn btn-outline-light ms-2"
                    style={{ borderRadius: "20px", padding: "5px 15px" }}
                  >
                    <i className="bi bi-box-arrow-right me-1"></i> Déconnexion
                  </button>
                </li>
              </>
            )}
          </ul>
        </div>
      </div>
    </nav>
  );
}
