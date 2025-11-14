import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { AuthProvider, useAuth } from "./context/UserAuth";

import Register from "./pages/Register";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import GestionBudget from "./pages/GestionBudget";
import GestionDepenses from "./pages/GestionDepenses";
import Navbar from "./components/Navbar";
function PrivateRoute({ element }) {
  const { isAuthenticated, loading } = useAuth();

  if (loading) {
    // Attendre la vérification du token avant d’afficher quoi que ce soit
    return <div className="text-center mt-5">Chargement...</div>;
  }

  // Une fois le loading terminé, on vérifie l’authentification
  return isAuthenticated ? element : <Navigate to="/login" replace />;
}


export default function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <div className="d-flex flex-column min-vh-100">
          <Navbar />
          <div className="flex-grow-1">
            <Routes>
              <Route path="/" element={<Navigate to="/dashboard" replace />} />
              <Route path="/register" element={<Register />} />
              <Route path="/login" element={<Login />} />

              {/* Routes protégées */}
              <Route path="/dashboard" element={<PrivateRoute element={<Dashboard />} />} />
              <Route path="/budgets" element={<PrivateRoute element={<GestionBudget />} />} />
              <Route path="/depenses" element={<PrivateRoute element={<GestionDepenses />} />} />

              <Route path="*" element={<Navigate to="/register" replace />} />
            </Routes>
          </div>
        </div>
      </AuthProvider>
    </BrowserRouter>
  );
}
