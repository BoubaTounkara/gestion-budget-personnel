import React, { useEffect, useState } from "react";
import {
  getDepenses,
  createDepense,
  deleteDepense,
} from "../services/budget/serviceDepense";

export default function GestionDepenses() {
  const [depenses, setDepenses] = useState([]);
  const [form, setForm] = useState({
    amount: "",
    date: "",
    category: "",
    description: "",
  });
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  // Charger les dépenses dès le montage
  useEffect(() => {
    fetchDepenses();
  }, []);

  // 🔹 Charger les dépenses depuis l’API
  const fetchDepenses = async () => {
    setLoading(true);
    try {
      const data = await getDepenses();
      setDepenses(data);
    } catch (err) {
      setMessage(err.message);
    } finally {
      setLoading(false);
    }
  };

  // 🔹 Soumettre une nouvelle dépense
  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage("");

    if (!form.amount || !form.date || !form.category) {
      setMessage("Veuillez remplir tous les champs obligatoires.");
      return;
    }

    try {
      const response = await createDepense(
        parseFloat(form.amount), // ✅ Montant en nombre
        form.date,
        form.category,
        form.description
      );
      setMessage(response.message || "✅ Dépense ajoutée avec succès !");
      setForm({ amount: "", date: "", category: "", description: "" });
      fetchDepenses();
    } catch (err) {
      setMessage(err.message || "Erreur lors de l’ajout de la dépense.");
    }
  };

  // 🔹 Supprimer une dépense
  const handleDelete = async (id) => {
    if (!window.confirm("Supprimer cette dépense ?")) return;
    try {
      const response = await deleteDepense(id);
      setMessage(response.message || "✅ Dépense supprimée !");
      fetchDepenses();
    } catch (err) {
      setMessage(err.message || "Erreur lors de la suppression.");
    }
  };

  return (
    <div className="container mt-4">
      <h2 className="mb-3">💸 Gestion des Dépenses</h2>

      {message && <div className="alert alert-info">{message}</div>}

      {/* ======== FORMULAIRE ======== */}
      <form onSubmit={handleSubmit} className="mb-4">
        <div className="row g-2">
          <div className="col-md-2">
            <input
              type="number"
              className="form-control"
              placeholder="Montant (€)"
              value={form.amount}
              onChange={(e) => setForm({ ...form, amount: e.target.value })}
              step="0.01"
              min="0"
              required
            />
          </div>
          <div className="col-md-2">
            <input
              type="date"
              className="form-control"
              value={form.date}
              onChange={(e) => setForm({ ...form, date: e.target.value })}
              required
            />
          </div>
          <div className="col-md-3">
            <select
              className="form-select"
              value={form.category}
              onChange={(e) => setForm({ ...form, category: e.target.value })}
              required
            >
              <option value="">Catégorie</option>
              <option value="alimentation">Alimentation</option>
              <option value="transport">Transport</option>
              <option value="logement">Logement</option>
              <option value="sante">Santé</option>
              <option value="loisirs">Loisirs</option>
              <option value="education">Éducation</option>
              <option value="vetements">Vêtements</option>
              <option value="autres">Autres</option>
            </select>
          </div>
          <div className="col-md-3">
            <input
              type="text"
              className="form-control"
              placeholder="Description (optionnel)"
              value={form.description}
              onChange={(e) =>
                setForm({ ...form, description: e.target.value })
              }
            />
          </div>
          <div className="col-md-2">
            <button type="submit" className="btn btn-success w-100">
              Ajouter
            </button>
          </div>
        </div>
      </form>

      {/* ======== TABLEAU ======== */}
      {loading ? (
        <p>Chargement...</p>
      ) : depenses.length === 0 ? (
        <p>Aucune dépense enregistrée.</p>
      ) : (
        <table className="table table-hover align-middle">
          <thead className="table-success">
            <tr>
              <th>Date</th>
              <th>Catégorie</th>
              <th>Montant (€)</th>
              <th>Description</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {depenses.map((d) => (
              <tr key={d.id}>
                <td>{d.date}</td>
                <td>{d.category_display || d.category}</td>
                <td>{d.amount}</td>
                <td>{d.description || "-"}</td>
                <td>
                  <button
                    onClick={() => handleDelete(d.id)}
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
