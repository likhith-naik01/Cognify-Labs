'use client'

import { create } from 'zustand'

interface SessionState {
  sessions: any[]
  setSessions: (sessions: any[]) => void
  addSession: (session: any) => void
  removeSession: (id: string) => void
  clearSessions: () => void
}

const sessionStore = create<SessionState>((set) => ({
  sessions: [],
  setSessions: (sessions: any[]) => set({ sessions }),
  addSession: (session: any) =>
    set((state) => ({ sessions: [...state.sessions, session] })),
  removeSession: (id: string) =>
    set((state) => ({
      sessions: state.sessions.filter((s) => s.id !== id),
    })),
  clearSessions: () => set({ sessions: [] }),
}))

export default sessionStore
