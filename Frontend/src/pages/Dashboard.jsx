import React, { useState, useEffect } from "react";
import api from "../services/api";
import { useNavigate } from "react-router-dom";
import "bootstrap/dist/css/bootstrap.min.css";
import "bootstrap-icons/font/bootstrap-icons.css";
import "../assets/public/Dashboard.css";

export default function Dashboard() {
  const [budgetMensuel, setBudgetMensuel] = useState(0);
  const [depenses, setDepenses] = useState([]);
  const [historique, setHistorique] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  // ==============================
  // 🔄 Chargement des données du backend
  // ==============================
  useEffect(() => {
    const fetchData = async () => {
      try {
        // 1️⃣ Charger le budget utilisateur
        const resBudget = await api.get("budget/budgets/");
        const budgets = resBudget.data;

        if (budgets && budgets.length > 0) {
          // on prend le plus récent
          const dernierBudget = budgets[budgets.length - 1];
          setBudgetMensuel(dernierBudget.amount || 0);
        }

        // 2️⃣ Charger les dépenses
        const resDepenses = await api.get("budget/expenses/");
        const depensesData = resDepenses.data;
        setDepenses(depensesData);

        // 3️⃣ Historique (5 dernières dépenses)
        const historiqueRecent = depensesData
          .slice(-5)
          .reverse()
          .map((item) => ({
            category: item.category,
            amount: item.amount,
            date: new Date(item.date).toLocaleDateString(),
          }));

        setHistorique(historiqueRecent);
      } catch (error) {
        console.error("❌ Erreur lors du chargement des données :", error.response?.data || error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  // ==============================
  // 📊 Calculs dynamiques
  // ==============================
  const depenseTotale = depenses.reduce((acc, d) => acc + (parseFloat(d.amount) || 0), 0);
  const reste = budgetMensuel - depenseTotale;
  const pourcentage = budgetMensuel > 0 ? ((depenseTotale / budgetMensuel) * 100).toFixed(1) : 0;
  const depassement = reste < 0;

  const getProgressColor = () => {
    if (pourcentage < 50) return "bg-success";
    if (pourcentage < 80) return "bg-warning";
    return "bg-danger";
  };

  if (loading) return <div className="text-center mt-5">Chargement...</div>;

  // ==============================
  // 🖼️ Rendu
  // ==============================
  return (
    <div className="dashboard-wrapper">
      {/* ===== Sidebar ===== */}
      <aside className="sidebar shadow-lg">
        <div className="sidebar-header">
          <i className="bi bi-cash-stack icon-logo"></i>
          <h2 className="app-title">Finance Manager</h2>
          <p className="subtitle">Suivi & analyse financière</p>
        </div>

        <nav className="menu">
          <button className="menu-btn active">
            <i className="bi bi-graph-up-arrow me-2"></i> Suivi du budget
          </button>
          <button className="menu-btn" onClick={() => navigate("/budgets")}>
            <i className="bi bi-wallet2 me-2"></i> Définir / Ajuster le budget
          </button>
          <button className="menu-btn" onClick={() => navigate("/depenses")}>
            <i className="bi bi-plus-circle me-2"></i> Ajouter une dépense
          </button>
          {/* Fonctionnalités MVP uniquement */}
        </nav>

        <footer className="sidebar-footer">
          <p className="version">v2.0 – Données réelles</p>
        </footer>
      </aside>

      {/* Déconnexion intégrée dans la navbar */}


      {/* ===== Contenu principal ===== */}
      <main className="main-content">
        <header className="header-bar d-flex align-items-center justify-content-between">
          <div>
            <h3 className="fw-bold text-success m-0">Suivi du budget en temps réel</h3>
            <p className="text-muted small mb-0">
              Données chargées depuis le backend Django.
            </p>
          </div>

          <div className="d-flex align-items-center gap-3">
            <div className="user-info d-flex align-items-center gap-2">
              <i className="bi bi-bell-fill text-success fs-5"></i>
              <div className="user-avatar bg-success text-white">
                <i className="bi bi-person"></i>
              </div>
              <span className="fw-semibold">Mon profil</span>
            </div>
          </div>
        </header>

        {/* ===== Résumé ===== */}
        <section className="summary-section fade-in">
          <div className="summary-card bg-success text-white shadow-sm">
            <i className="bi bi-piggy-bank fs-3 mb-2"></i>
            <h6 className="text-uppercase mb-1">Budget mensuel</h6>
            <p className="fs-3 fw-bold mb-0">{budgetMensuel} $</p>
            <small>Montant alloué</small>
          </div>

          <div className="summary-card bg-danger text-white shadow-sm">
            <i className="bi bi-cart-check fs-3 mb-2"></i>
            <h6 className="text-uppercase mb-1">Dépenses totales</h6>
            <p className="fs-3 fw-bold mb-0">{depenseTotale} $</p>
            <small>Somme dépensée</small>
          </div>

          <div className="summary-card bg-teal text-white shadow-sm">
            <i className="bi bi-wallet2 fs-3 mb-2"></i>
            <h6 className="text-uppercase mb-1">Solde restant</h6>
            <p className="fs-3 fw-bold mb-0">
              {reste < 0 ? `-${Math.abs(reste)}` : reste} $
            </p>
            <small>Disponible</small>
          </div>
        </section>

        {/* ===== Progression ===== */}
        <section className="card shadow-sm mt-4 fade-in">
          <div className="card-body">
            <h5 className="text-success fw-semibold">État d’avancement du budget</h5>
            <p className="text-muted mb-1">
              Dépenses utilisées : <strong>{pourcentage}%</strong>
            </p>

            <div className="progress" style={{ height: "28px" }}>
              <div
                className={`progress-bar progress-bar-striped progress-bar-animated ${getProgressColor()}`}
                style={{
                  width: `${Math.min(pourcentage, 100)}%`,
                  transition: "width 1s ease-in-out",
                }}
              >
                {pourcentage} %
              </div>
            </div>

            <div
              className={`alert mt-4 border-0 ${
                depassement ? "alert-danger" : "alert-success"
              }`}
            >
              {depassement ? (
                <>
                  🚨 <strong>Dépassement détecté !</strong> Vous avez dépassé votre
                  budget de <strong>{Math.abs(reste)} $</strong>.
                </>
              ) : (
                <>
                  ✅ <strong>Budget maîtrisé</strong> – il vous reste{" "}
                  <strong>{reste} $</strong> avant la limite.
                </>
              )}
            </div>
          </div>
        </section>

        {/* ===== Historique ===== */}
        <section className="card shadow-sm mt-4 fade-in">
          <div className="card-body">
            <h5 className="text-success fw-semibold mb-3">🕒 Dernières dépenses</h5>
            {historique.length === 0 ? (
              <p className="text-muted">Aucune dépense enregistrée.</p>
            ) : (
              <ul className="list-group small">
                {historique.map((item, i) => (
                  <li
                    key={i}
                    className="list-group-item d-flex justify-content-between align-items-center"
                  >
                    <span>
                      <i className="bi bi-arrow-right-circle me-2 text-success"></i>
                      {item.category}
                    </span>
                    <span className="fw-bold">{item.amount} $</span>
                    <span className="text-muted small">{item.date}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </section>
      </main>
    </div>
  );
}
