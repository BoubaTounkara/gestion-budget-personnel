import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitest.dev/config/
export default defineConfig({
  plugins: [react()],
  test: {
    environment: 'jsdom',
    setupFiles: ['./src/setupTests.js'],
    coverage: {
      reporter: ['text', 'lcov'], // affiche dans la CI + export lcov
      provider: 'v8',
      // (Optionnel) seuil global ; on laisse 0, car notre DoD vise 80% sur "code modifié"
      thresholds: { lines: 0, functions: 0, branches: 0, statements: 0 }
    },
  
    include: ['src/**/*.{test,spec}.{js,jsx,ts,tsx}']
  }
})
