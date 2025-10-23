import api from "../api";

export const resetPassword = async (token, newPassword) => {
  try {
    const response = await api.post("user/reset-password/", {
      token,
      newPassword,
    });
    return response.data;
  } catch (error) {
    throw error.response?.data || { message: "Erreur de réinitialisation" };
  }
};
