import { expect, afterEach } from 'vitest'
import * as matchers from '@testing-library/jest-dom/matchers'
import { cleanup } from '@testing-library/react'

// Nettoyer le DOM après chaque test
afterEach(() => {
  cleanup()
})

// Étendre expect avec les matchers jest-dom
expect.extend(matchers)

