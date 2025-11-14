// src/pages/GestionBudget.jsx
import React, { useEffect, useState } from "react";
import {
  getBudgets,
  createBudget,
  updateBudget,
  deleteBudget,
} from "../services/budget/serviceBudget";

export default function GestionBudget() {
  const [budgets, setBudgets] = useState([]);
  const [form, setForm] = useState({ amount: "", month: "", year: "" });
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  // Charger tous les budgets au montage
  useEffect(() => {
    fetchBudgets();
  }, []);

  const fetchBudgets = async () => {
    setLoading(true);
    try {
      const data = await getBudgets();
      setBudgets(data);
    } catch (err) {
      setMessage(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!form.amount || !form.month || !form.year) {
      setMessage("Veuillez remplir tous les champs");
      return;
    }

    try {
      const response = await createBudget(form.amount, form.month, form.year);
      setMessage(response.message || "Budget créé !");
      fetchBudgets();
      setForm({ amount: "", month: "", year: "" });
    } catch (err) {
      setMessage(err.message);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm("Voulez-vous vraiment supprimer ce budget ?")) return;
    try {
      const response = await deleteBudget(id);
      setMessage(response.message);
      fetchBudgets();
    } catch (err) {
      setMessage(err.message);
    }
  };

  // ✅ Ajuster le budget existant
  const handleAdjust = async (budget) => {
    const nouveauMontant = prompt(
      `Montant actuel : ${budget.amount} €\nEntrez le nouveau montant :`
    );

    if (!nouveauMontant || isNaN(nouveauMontant)) {
      alert("Veuillez entrer un montant valide.");
      return;
    }

    try {
      const response = await updateBudget(budget.id, parseFloat(nouveauMontant));
      setMessage(response.message || "Budget ajusté avec succès !");
      fetchBudgets();
    } catch (err) {
      setMessage(err.message);
    }
  };

  return (
    <div className="container mt-4">
      <h2 className="mb-3">💰 Gestion des Budgets</h2>

      {message && <div className="alert alert-info">{message}</div>}

      {/* Formulaire */}
      <form onSubmit={handleSubmit} className="mb-4">
        <div className="row g-2">
          <div className="col-md-3">
            <input
              type="number"
              className="form-control"
              placeholder="Montant (€)"
              value={form.amount}
              onChange={(e) => setForm({ ...form, amount: e.target.value })}
            />
          </div>
          <div className="col-md-3">
            <select
              className="form-select"
              value={form.month}
              onChange={(e) => setForm({ ...form, month: e.target.value })}
            >
              <option value="">Mois</option>
              {[
                "Janvier",
                "Février",
                "Mars",
                "Avril",
                "Mai",
                "Juin",
                "Juillet",
                "Août",
                "Septembre",
                "Octobre",
                "Novembre",
                "Décembre",
              ].map((m, i) => (
                <option key={i + 1} value={i + 1}>
                  {m}
                </option>
              ))}
            </select>
          </div>
          <div className="col-md-3">
            <input
              type="number"
              className="form-control"
              placeholder="Année"
              value={form.year}
              onChange={(e) => setForm({ ...form, year: e.target.value })}
            />
          </div>
          <div className="col-md-3">
            <button type="submit" className="btn btn-success w-100">
              Ajouter un budget
            </button>
          </div>
        </div>
      </form>

      {/* Tableau */}
      {loading ? (
        <p>Chargement...</p>
      ) : budgets.length === 0 ? (
        <p>Aucun budget trouvé.</p>
      ) : (
        <table className="table table-striped align-middle">
          <thead className="table-success">
            <tr>
              <th>Mois</th>
              <th>Année</th>
              <th>Montant (€)</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {budgets.map((b) => (
              <tr key={b.id}>
                <td>{b.month_name}</td>
                <td>{b.year}</td>
                <td>{b.amount}</td>
                <td>
                  <button
                    onClick={() => handleAdjust(b)}
                    className="btn btn-sm btn-outline-primary me-2"
                  >
                    Ajuster budget
                  </button>
                  <button
                    onClick={() => handleDelete(b.id)}
                    className="btn btn-sm btn-outline-danger"
                  >
                    Supprimer
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
