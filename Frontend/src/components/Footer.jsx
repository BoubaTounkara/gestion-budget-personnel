import React from "react";
import "bootstrap/dist/css/bootstrap.min.css";
import "../assets/public/Footer.css";

export default function Footer() {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="finance-footer text-light py-4 mt-auto">
      <div className="container text-center">
        {/* Logo & nom */}
        <h5 className="fw-bold mb-2">
          <i className="bi bi-cash-coin me-2 text-success"></i>
          Gestion<span className="text-emerald">Budget</span>
        </h5>

        

        {/* Réseaux sociaux */}
        <div className="d-flex justify-content-center gap-3 mb-3">
          <a href="https://facebook.com" className="social-icon" aria-label="Facebook">
            <i className="bi bi-facebook"></i>
          </a>
          <a href="https://instagram.com" className="social-icon" aria-label="Instagram">
            <i className="bi bi-instagram"></i>
          </a>
          <a href="https://linkedin.com" className="social-icon" aria-label="LinkedIn">
            <i className="bi bi-linkedin"></i>
          </a>
        </div>

        {/* Texte bas */}
        <small className="text-footer">
          © {currentYear} <span className="text-emerald">GestionBudget</span>. Tous droits réservés.
        </small>
      </div>
    </footer>
  );
}
