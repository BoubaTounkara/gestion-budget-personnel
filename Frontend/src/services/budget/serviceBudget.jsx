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
 * 📝 Modifier un budget existant
 */
export const updateBudget = async (id, amount, month, year) => {
  try {
    const response = await api.put(`budget/budgets/${id}/`, { amount, month, year });
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Erreur lors de la mise à jour du budget");
  }
};

/**
 * ❌ Supprimer un budget
 */
export const deleteBudget = async (id) => {
  try {
    const response = await api.delete(`budget/budgets/${id}/`);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Erreur lors de la suppression du budget");
  }
};

/**
 * 📆 Récupérer le budget du mois en cours
 */
export const getCurrentMonthBudget = async () => {
  try {
    const response = await api.get("budget/budgets/current-month/");
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Aucun budget trouvé pour ce mois");
  }
};

/**
 * 📊 Récupérer le résumé d’un budget (avec dépenses par catégorie)
 */
export const getBudgetSummary = async (year, month) => {
  try {
    const url = year && month
      ? `budget/budgets/summary/${year}/${month}/`
      : "budget/budgets/summary/";
    const response = await api.get(url);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || "Erreur lors du chargement du résumé");
  }
};
