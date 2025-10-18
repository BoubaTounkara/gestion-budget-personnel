import React, { useState } from "react";

function uid() {
  return Math.random().toString(36).slice(2) + Date.now().toString(36);
}

export default function ForgotPassword() {
  const [email, setEmail] = useState("");
  const [info, setInfo] = useState("");

  const onSubmit = (e) => {
    e.preventDefault();
    const users = JSON.parse(localStorage.getItem("users") || "[]");
    const user = users.find(u => u.email === email.trim().toLowerCase());

    // message neutre (sécurité) même si l'email n'existe pas
    if (!user) { setInfo("Si un compte existe, un email a été envoyé. (simulation)"); return; }

    const token = uid();
    const payload = { email: user.email, token, exp: Date.now() + 15 * 60 * 1000 }; // 15 min
    localStorage.setItem("resetToken", JSON.stringify(payload));
    setInfo(`Lien envoyé (simulation) : /reset?token=${token}`);
  };

  return (
    <div style={styles.page}>
      <div style={styles.card}>
        <h2 style={styles.title}>Mot de passe oublié</h2>
        <form onSubmit={onSubmit} style={styles.form}>
          <label style={styles.label}>Votre email</label>
          <input
            style={styles.input}
            value={email}
            onChange={(e)=>setEmail(e.target.value)}
            placeholder="exemple@mail.com"
          />
          <button style={styles.button}>Envoyer le lien</button>
        </form>
        {info && <div style={styles.info} aria-live="polite">{info}</div>}
        <div style={{marginTop:10}}>
          <a href="/login" style={styles.link}>Retour connexion</a>
        </div>
      </div>
    </div>
  );
}

const styles = {
  page:{minHeight:"100vh",display:"flex",justifyContent:"center",alignItems:"center",background:"linear-gradient(135deg,#0f172a,#1e293b)"},
  card:{background:"#fff",padding:36,borderRadius:16,width:"100%",maxWidth:420,boxShadow:"0 12px 40px rgba(0,0,0,.25)",textAlign:"center"},
  title:{marginBottom:16,fontSize:24,fontWeight:700,color:"#1e293b"},
  form:{textAlign:"left"},
  label:{display:"block",marginBottom:6,color:"#334155",fontWeight:600},
  input:{width:"100%",padding:12,borderRadius:10,border:"1px solid #cbd5e1",background:"#f8fafc",color:"#1e293b"},
  button:{width:"100%",padding:12,marginTop:10,background:"#2563eb",color:"#fff",border:"none",borderRadius:10,fontWeight:600,cursor:"pointer"},
  info:{marginTop:12,color:"#0f766e",fontSize:14},
  link:{color:"#2563eb",textDecoration:"none"}
};
