import { render, screen } from '@testing-library/react'
import App from './App'

test('affiche le composant App sans erreur', () => {
  render(<App />)
  // adapte ce texte à ce que tu affiches dans App.jsx (un titre, un bouton, etc.)
  expect(screen.getByText(/gestion/i)).toBeInTheDocument()
})
