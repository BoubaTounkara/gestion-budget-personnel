// src/services/budget/serviceBudget.js
import api from "../api";

/**
 * 📘 Récupérer tous les budgets de l'utilisateur connecté
 */
export const getBudgets = async () => {
  try {
    const response = await api.get("budget/budgets/");
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Erreur lors du chargement des budgets");
  }
};

/**
 * ➕ Créer un nouveau budget
 */
export const createBudget = async (amount, month, year) => {
  try {
    const response = await api.post("budget/budgets/", { amount, month, year });
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Erreur lors de la création du budget");
  }
};

/**
 * 🧾 Ajuster un budget (mise à jour partielle)
 */
export const updateBudget = async (id, amount) => {
  try {
    // PATCH = mise à jour partielle (seulement le montant)
    const response = await api.patch(`budget/budgets/${id}/`, { amount });
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Erreur lors de l'ajustement du budget");
  }
};


export const deleteBudget = async (id) => {
  try {
    const response = await api.delete(`budget/budgets/${id}/`);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Erreur lors de la suppression du budget");
  }
};
