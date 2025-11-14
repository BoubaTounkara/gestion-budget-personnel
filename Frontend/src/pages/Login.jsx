import React, { use, useState } from "react";
import { useNavigate } from "react-router-dom";
import { loginUser } from "../services/auth/serviceLogin";
import { useAuth } from "../context/UserAuth";
import "../assets/public/Login.css";
import "bootstrap/dist/css/bootstrap.min.css";


export default function Login() {
  const [email, setEmail] = useState("");
  const [pwd, setPwd] = useState("");
  const [message, setMessage] = useState("");
  const [type, setType] = useState("");
  const navigate = useNavigate();
  const {login} = useAuth();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage("");
    setType("");

    try {
      // 🔐 Appel à l'API
      const data = await loginUser(email, pwd);

      console.log("Réponse backend login :", data);


      setMessage(data.message || "Connexion réussie !");
      setType("success");

      // ✅ Si la connexion réussit, on stocke le token (si tu en as un)
      const token = data.token || data.access; // selon la structure de ta réponse
      if (token) {
        localStorage.setItem("token", token);
        login(token); // Met à jour le contexte d'authentification
        navigate("/dashboard", { replace: true });
      } else {
        setMessage("Token de connexion manquant");
        setType("error");
      }


    } catch (err) {
      setMessage(err.message || "Erreur de connexion");
      setType("error");
    }
  };


  return (
    <div className="login-wrapper d-flex align-items-center justify-content-center">
      <div className="login-container shadow-lg">
        <div className="text-center mb-4">
          <h2 className="fw-bold text-success">Bienvenue </h2>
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

          {/* MVP uniquement - Lien mot de passe oublié supprimé */}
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
