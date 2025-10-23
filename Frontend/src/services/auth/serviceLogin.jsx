// services/auth/serviceLogin.jsx
import api from "../api";


export const loginUser = async (email, password) => {
  try {
    const response = await api.post("user/login/", { email, password });
    const data = response.data;


    // Stockage local des informations de session
    localStorage.setItem("accessToken", data.access);
    localStorage.setItem("refreshToken", data.refresh);
    localStorage.setItem("userEmail", data.email);
    localStorage.setItem("userId", data.user_id);

    return data;
  } catch (error) {
    // --- Cas où le backend répond avec un statut HTTP
    if (error.response) {
      const { status, data } = error.response;

      // 400 : email ou mot de passe non fourni / format invalide
      if (status === 400) {
        // Exemple : {"password": ["Mot de passe requis"]}
        if (data.password) {
          return Promise.reject({ message: data.password[0] });
        }
        if (data.email) {
          return Promise.reject({ message: data.email[0] });
        }
      }

      // 401 : identifiants invalides
      if (status === 401 && data.message) {
        return Promise.reject({ message: data.message });
      }
    }

    // --- Cas d’erreur réseau ou absence de réponse
    return Promise.reject({ message: "Erreur de connexion au serveur" });
  }
};

/**
 * Déconnexion (efface les tokens du stockage local)
 */
export const logoutUser = () => {
  localStorage.removeItem("accessToken");
  localStorage.removeItem("refreshToken");
  localStorage.removeItem("userEmail");
  localStorage.removeItem("userId");
};
