'use client'

import { create } from 'zustand'
import apiClient, { ApiClient } from '@/lib/api'

interface StoreState {
  apiClient: ApiClient
  isLoading: boolean
  setLoading: (loading: boolean) => void
  currentSession: any | null
  setCurrentSession: (session: any) => void
}

const useStore = create<StoreState>((set) => ({
  apiClient,
  isLoading: false,
  setLoading: (loading: boolean) => set({ isLoading: loading }),
  currentSession: null,
  setCurrentSession: (session: any) => set({ currentSession: session }),
}))

export default useStore
