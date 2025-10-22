import { render, screen } from '@testing-library/react'
import '@testing-library/jest-dom'
import App from './App'

describe('Composant App', () => {
  test('affiche le texte principal "Vite + React"', () => {
    render(<App />)
    const titleElement = screen.getByText(/Vite \+ React/i)
    expect(titleElement).toBeInTheDocument()
  })

  test('le bouton d’incrémentation est affiché', () => {
    render(<App />)
    const button = screen.getByRole('button', { name: /count is/i })
    expect(button).toBeInTheDocument()
  })
})
