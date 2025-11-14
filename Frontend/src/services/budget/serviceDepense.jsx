import api from "../api";

/**
 * 📘 Récupérer toutes les dépenses
 */
export const getDepenses = async (params = {}) => {
  try {
    const response = await api.get("budget/expenses/", { params });
    return response.data;
  } catch (error) {
    console.error("❌ Erreur getDepenses:", error.response?.data || error);
    throw new Error(
      error.response?.data?.message ||
        "Erreur lors du chargement des dépenses."
    );
  }
};

/**
 * ➕ Ajouter une dépense
 */
export const createDepense = async (amount, date, category, description = "") => {
  try {
    const response = await api.post("budget/expenses/", {
      amount,
      date,
      category,
      description,
    });
    return response.data;
  } catch (error) {
    console.error("❌ Erreur createDepense:", error.response?.data || error);

    // 🔍 Détails des erreurs Django REST Framework
    if (error.response?.data) {
      const errData = error.response.data;
      if (errData.amount) throw new Error(errData.amount[0]);
      if (errData.date) throw new Error(errData.date[0]);
      if (errData.category) throw new Error(errData.category[0]);
      if (errData.non_field_errors)
        throw new Error(errData.non_field_errors[0]);
    }

    throw new Error("Erreur lors de l’ajout de la dépense.");
  }
};

/**
 * ❌ Supprimer une dépense
 */
export const deleteDepense = async (id) => {
  try {
    const response = await api.delete(`budget/expenses/${id}/`);
    return response.data;
  } catch (error) {
    console.error("❌ Erreur deleteDepense:", error.response?.data || error);
    throw new Error(
      error.response?.data?.message ||
        "Erreur lors de la suppression de la dépense."
    );
  }
};
