import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitest.dev/config/
export default defineConfig({
  plugins: [react()],
  test: {
  environment: 'happy-dom',
  setupFiles: ['./src/setupTests.js'],
  coverage: {
    reporter: ['text','lcov'],
    provider: 'v8',
    thresholds: { lines: 0, functions: 0, branches: 0, statements: 0 }
  },
  include: ['src/**/*.{test,spec}.{js,jsx,ts,tsx}']
}
})
