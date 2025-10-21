import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const [session, setSession] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const s = JSON.parse(localStorage.getItem("session") || "null");
    if (!s) { navigate("/login"); return; }  // protège l'accès si pas connecté
    setSession(s);
  }, [navigate]);

  return (
    <div style={{minHeight:"100vh",display:"flex",justifyContent:"center",alignItems:"center",background:"linear-gradient(135deg,#0f172a,#1e293b)"}}>
      <div style={{background:"#fff",padding:36,borderRadius:16,boxShadow:"0 12px 40px rgba(0,0,0,.25)"}}>
        <h2 style={{color:"#1e293b"}}>Bienvenue 👋</h2>
        <p style={{color:"#334155"}}>Vous êtes connecté{session?.email ? ` : ${session.email}` : ""}.</p>
      </div>
    </div>
  );
}
