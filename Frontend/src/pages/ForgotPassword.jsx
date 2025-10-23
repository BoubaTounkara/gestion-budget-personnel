import React, { useState } from "react";
import { sendResetEmail } from "../services/auth/serviceForgotPassword";
import "bootstrap/dist/css/bootstrap.min.css";
import "../assets/public/ForgotPassword.css";

export default function ForgotPassword() {
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState("");
  const [type, setType] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage("");
    setType("");
    setLoading(true);

    try {
      const data = await sendResetEmail(email);
      setMessage(data.message || "Si un compte existe, un lien a été envoyé à votre email ✅");
      setType("success");
    } catch (err) {
      setMessage(err.message || "Erreur lors de l’envoi du lien ❌");
      setType("error");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="forgot-wrapper d-flex align-items-center justify-content-center">
      <div className="forgot-container shadow-lg">
        <div className="text-center mb-4">
          <h2 className="fw-bold text-success">Mot de passe oublié 🔑</h2>
          <p className="text-muted">
            Entrez votre adresse email pour recevoir un lien de réinitialisation.
          </p>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">Adresse email</label>
            <input
              type="email"
              className="form-control"
              placeholder="exemple@mail.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          {message && (
            <div
              className={`alert mt-3 ${
                type === "success" ? "alert-success" : "alert-danger"
              }`}
              role="alert"
            >
              {message}
            </div>
          )}

          <button
            type="submit"
            className="btn btn-success w-100 mt-3"
            disabled={loading}
          >
            {loading ? "Envoi en cours..." : "Envoyer le lien"}
          </button>

          <div className="text-center mt-3">
            <a href="/login" className="link-green text-decoration-none fw-semibold">
              Retour à la connexion
            </a>
          </div>
        </form>
      </div>
    </div>
  );
}
