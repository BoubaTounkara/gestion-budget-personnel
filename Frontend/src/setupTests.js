cat > src/setupTests.js << 'JS'
import { expect, afterEach } from 'vitest'
import matchers from '@testing-library/jest-dom/matchers'
import { cleanup } from '@testing-library/react'

// Ajoute les matchers jest-dom (toBeInTheDocument, etc.) à Vitest
expect.extend(matchers)

// Nettoie le DOM après chaque test
afterEach(() => {
  cleanup()
})
JS
