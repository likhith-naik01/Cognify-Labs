'use client'

import { useState, useCallback } from 'react'
import useStore from '@/store/useStore'

interface AuthState {
  user: any | null
  token: string | null
  isAuthenticated: boolean
}

export const useAuth = () => {
  const [auth, setAuth] = useState<AuthState>({
    user: null,
    token: null,
    isAuthenticated: false,
  })

  const login = useCallback(async (email: string, password: string) => {
    try {
      // TODO: Implement actual login API call
      setAuth({
        user: { email },
        token: 'dummy_token',
        isAuthenticated: true,
      })
    } catch (error) {
      console.error('Login failed:', error)
    }
  }, [])

  const logout = useCallback(() => {
    setAuth({ user: null, token: null, isAuthenticated: false })
  }, [])

  return { ...auth, login, logout }
}
