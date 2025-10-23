// services/auth/serviceRegister.jsx
import api from "../api";

/**
 * 🔐 Enregistrement d’un nouvel utilisateur
 * @param {string} email
 * @param {string} password
 * @param {string} nom
 * @param {string} prenom
 * @param {string} date_naissance (format YYYY-MM-DD)
 */
export const registerUser = async (email, password, nom, prenom, date_naissance) => {
  try {
    const response = await api.post("user/register/", {
      email,
      password,
      nom,
      prenom,
      date_naissance,
    });

    // ✅ Backend retourne {"message": "Compte créé avec succès"}
    return response.data;

  } catch (error) {
    // --- Cas où Django renvoie une erreur 400 (validation)
    if (error.response) {
      const { status, data } = error.response;

      if (status === 400) {
        // --- Erreurs de validation personnalisées
        if (data.message) {
          return Promise.reject({ message: data.message });
        }
        if (data.email) {
          return Promise.reject({ message: data.email[0] });
        }
        if (data.password) {
          return Promise.reject({ message: data.password[0] });
        }
        if (data.nom) {
          return Promise.reject({ message: data.nom[0] });
        }
        if (data.prenom) {
          return Promise.reject({ message: data.prenom[0] });
        }
        if (data.date_naissance) {
          return Promise.reject({ message: data.date_naissance[0] });
        }
      }

      // --- Autre erreur HTTP (401, 500, etc.)
      return Promise.reject({ message: "Erreur de validation des données." });
    }

    // --- Cas d’erreur réseau (serveur injoignable)
    return Promise.reject({ message: "Erreur de connexion au serveur." });
  }
};
