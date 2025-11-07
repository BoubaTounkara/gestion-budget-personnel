import React, { createContext, useContext, useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api"; // ✅ pour appliquer le header globalement

const AuthContext = createContext();

// Hook pour utiliser le contexte
export const useAuth = () => useContext(AuthContext);

export const AuthProvider = ({ children }) => {
  const navigate = useNavigate();
  const [token, setToken] = useState(localStorage.getItem("token"));
  const [loading, setLoading] = useState(true);

  // ✅ Vérifie au démarrage si un token existe
  useEffect(() => {
    const savedToken = localStorage.getItem("token");

    if (savedToken) {
      setToken(savedToken);
      // ✅ Configure Axios pour toutes les requêtes
      api.defaults.headers.Authorization = `Bearer ${savedToken}`;
    }

    // 🔹 Qu’il y ait un token ou pas, on termine le chargement
    setLoading(false);
  }, []); // <== Pas besoin de dépendance sur token

  // 🔐 Connexion : enregistre le token et redirige
  const login = (tokenValue) => {
    localStorage.setItem("token", tokenValue);
    setToken(tokenValue);
    api.defaults.headers.Authorization = `Bearer ${tokenValue}`;
    navigate("/dashboard", { replace: true });
  };

  // 🚪 Déconnexion : supprime le token
  const logout = () => {
    localStorage.removeItem("token");
    setToken(null);
    delete api.defaults.headers.Authorization;
    navigate("/login", { replace: true });
  };

  return (
    <AuthContext.Provider
      value={{
        token,
        isAuthenticated: !!token, // ✅ true si token présent
        login,
        logout,
        loading,
      }}
    >
      {!loading && children}
    </AuthContext.Provider>
  );
};
