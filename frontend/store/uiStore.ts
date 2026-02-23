'use client'

import { create } from 'zustand'

interface UiState {
  sidebarOpen: boolean
  toggleSidebar: () => void
  theme: 'light' | 'dark'
  setTheme: (theme: 'light' | 'dark') => void
  notification: { message: string; type: string } | null
  setNotification: (notification: { message: string; type: string } | null) => void
}

const uiStore = create<UiState>((set) => ({
  sidebarOpen: false,
  toggleSidebar: () =>
    set((state) => ({ sidebarOpen: !state.sidebarOpen })),
  theme: 'dark',
  setTheme: (theme: 'light' | 'dark') => set({ theme }),
  notification: null,
  setNotification: (notification: { message: string; type: string } | null) =>
    set({ notification }),
}))

export default uiStore
