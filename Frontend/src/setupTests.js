import { expect, afterEach } from 'vitest'
import matchers from '@testing-library/jest-dom/matchers'
import { cleanup } from '@testing-library/react'

// ajoute les matchers jest-dom à vitest (toBeInTheDocument, etc.)
expect.extend(matchers)

// nettoie le DOM après chaque test
afterEach(() => {
  cleanup()
})
