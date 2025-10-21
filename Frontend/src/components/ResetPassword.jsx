import React, { useMemo, useState } from "react";
import { useSearchParams, useNavigate } from "react-router-dom";

async function hashPassword(plain) {
  const enc = new TextEncoder().encode(plain);
  const buf = await window.crypto.subtle.digest("SHA-256", enc);
  const arr = Array.from(new Uint8Array(buf));
  return arr.map(b => b.toString(16).padStart(2, "0")).join("");
}
const strongPass = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&~#^+=._-]).{8,}$/;

export default function ResetPassword() {
  const [sp] = useSearchParams();
  const token = useMemo(()=> sp.get("token") || "", [sp]);
  const [pwd, setPwd] = useState("");
  const [confirm, setConfirm] = useState("");
  const [msg, setMsg] = useState("");
  const nav = useNavigate();

  const payload = useMemo(() => {
    try { return JSON.parse(localStorage.getItem("resetToken") || "null"); }
    catch { return null; }
  }, []);

  const isValidToken = payload && payload.token === token && Date.now() < payload.exp;

  const onSubmit = async (e) => {
    e.preventDefault();
    if (!isValidToken) { setMsg("Lien invalide ou expiré."); return; }
    if (!strongPass.test(pwd)) { setMsg("Mot de passe trop faible."); return; }
    if (pwd !== confirm) { setMsg("Les mots de passe ne correspondent pas."); return; }

    const users = JSON.parse(localStorage.getItem("users") || "[]");
    const idx = users.findIndex(u => u.email === payload.email);
    if (idx === -1) { setMsg("Utilisateur introuvable."); return; }

    users[idx].passwordHash = await hashPassword(pwd);
    localStorage.setItem("users", JSON.stringify(users));
    localStorage.removeItem("resetToken"); // invalide l'ancien lien

    setMsg("Mot de passe mis à jour ✅ Redirection vers la connexion…");
    setTimeout(() => nav("/login"), 900);
  };

  return (
    <div style={styles.page}>
      <div style={styles.card}>
        <h2 style={styles.title}>Définir un nouveau mot de passe</h2>
        {!isValidToken ? (
          <div style={styles.error} aria-live="polite">Lien invalide ou expiré.</div>
        ) : (
          <form onSubmit={onSubmit} style={styles.form}>
            <label style={styles.label}>Nouveau mot de passe</label>
            <input style={styles.input} type="password" value={pwd} onChange={e=>setPwd(e.target.value)} placeholder="********"/>
            <small style={{color:"#64748b"}}>8+, 1 maj, 1 min, 1 chiffre, 1 spécial.</small>

            <label style={{...styles.label, marginTop:10}}>Confirmer</label>
            <input style={styles.input} type="password" value={confirm} onChange={e=>setConfirm(e.target.value)} placeholder="********"/>

            {msg && <div aria-live="polite" style={{marginTop:10, color: msg.includes("✅")?"#16a34a":"#dc2626"}}>{msg}</div>}
            <button style={styles.button}>Valider</button>
          </form>
        )}
        <div style={{marginTop:10}}>
          <a href="/forgot" style={styles.link}>Refaire une demande</a>
        </div>
      </div>
    </div>
  );
}

const styles = {
  page:{minHeight:"100vh",display:"flex",justifyContent:"center",alignItems:"center",background:"linear-gradient(135deg,#0f172a,#1e293b)"},
  card:{background:"#fff",padding:36,borderRadius:16,width:"100%",maxWidth:460,boxShadow:"0 12px 40px rgba(0,0,0,.25)",textAlign:"center"},
  title:{marginBottom:16,fontSize:24,fontWeight:700,color:"#1e293b"},
  form:{textAlign:"left"},
  label:{display:"block",marginBottom:6,color:"#334155",fontWeight:600},
  input:{width:"100%",padding:12,borderRadius:10,border:"1px solid #cbd5e1",background:"#f8fafc",color:"#1e293b"},
  button:{width:"100%",padding:12,marginTop:12,background:"#2563eb",color:"#fff",border:"none",borderRadius:10,fontWeight:600,cursor:"pointer"},
  error:{color:"#dc2626"},
  link:{color:"#2563eb",textDecoration:"none"}
};
