// services/auth/serviceForgotPassword.jsx
import api from "../api";

export const sendResetEmail = async (email) => {
  try {
    const response = await api.post("user/reset-request/", { email });
    return response.data;
  } catch (error) {
    throw error.response?.data || { message: "Erreur lors de l’envoi du lien" };
  }
};
