// src/services/api.jsx
import axios from "axios";

// ✅ Création de l’instance Axios
const api = axios.create({
  baseURL: "http://localhost:8000/api/",
  headers: {
    "Content-Type": "application/json",
  },
});

// ✅ Intercepteur pour ajouter le token automatiquement
api.interceptors.request.use(
  (config) => {
    const path = (config.url || "").toLowerCase();

    // ✅ Détection fiable des routes d'auth MVP uniquement
    const isAuthRoute =
      path.includes("user/login") ||
      path.includes("user/register");

    // 🔐 Si ce n’est pas une route d’auth, on ajoute le token
    if (!isAuthRoute) {
      const token = localStorage.getItem("accessToken");
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
    }

    return config;
  },
  (error) => Promise.reject(error)
);

// ✅ Intercepteur pour gérer les erreurs globales
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      const { status } = error.response;

      if (status === 401) {
        console.warn("⚠️ Token expiré ou non autorisé — suppression locale du token");
        // Supprimer les tokens expirés
        localStorage.removeItem("accessToken");
        localStorage.removeItem("refreshToken");
      }

      if (status === 403) {
        console.warn("🚫 Accès refusé — permission insuffisante");
      }
    } else if (error.request) {
      console.error("❌ Aucun serveur n’a répondu (erreur réseau)");
    } else {
      console.error("⚙️ Erreur de configuration de la requête :", error.message);
    }

    return Promise.reject(error);
  }
);

// ✅ Export par défaut obligatoire
export default api;
