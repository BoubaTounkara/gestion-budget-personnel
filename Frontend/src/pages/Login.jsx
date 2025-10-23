import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { loginUser } from "../services/auth/serviceLogin";
import "../assets/public/Login.css";
import "bootstrap/dist/css/bootstrap.min.css";

export default function Login() {
  const [email, setEmail] = useState("");
  const [pwd, setPwd] = useState("");
  const [message, setMessage] = useState("");
  const [type, setType] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage("");
    setType("");

    try {
      const data = await loginUser(email, pwd);
      setMessage(data.message || "Connexion réussie !");
      setType("success");
      setTimeout(() => navigate("/dashboard"), 1000);
    } catch (err) {
      setMessage(err.message || "Erreur de connexion");
      setType("error");
    }
  };

  return (
    <div className="login-wrapper d-flex align-items-center justify-content-center">
      <div className="login-container shadow-lg">
        <div className="text-center mb-4">
          <h2 className="fw-bold text-success">Bienvenue 👋</h2>
          <p className="text-muted">Connectez-vous pour accéder à votre espace</p>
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

          <div className="mb-3">
            <label className="form-label fw-semibold text-dark">Mot de passe</label>
            <input
              type="password"
              className="form-control"
              placeholder="********"
              value={pwd}
              onChange={(e) => setPwd(e.target.value)}
              required
            />
          </div>

          {message && (
            <div
              className={`alert ${
                type === "success" ? "alert-success" : "alert-danger"
              } mt-3`}
              role="alert"
            >
              {message}
            </div>
          )}

          <button type="submit" className="btn btn-success w-100 mt-3">
            Se connecter
          </button>

          <div className="text-center mt-3">
            <a href="/forgot" className="link-green text-decoration-none">
              Mot de passe oublié ?
            </a>
          </div>
        </form>

        <div className="mt-4 text-center">
          <p className="text-muted mb-0">
            Pas encore de compte ?{" "}
            <a
              href="/register"
              className="link-green text-decoration-none fw-semibold"
            >
              Inscrivez-vous
            </a>
          </p>
        </div>
      </div>
    </div>
  );
}
