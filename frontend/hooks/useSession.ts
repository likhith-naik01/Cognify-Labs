'use client'

import { useState, useCallback } from 'react'
import sessionStore from '@/store/sessionStore'

export const useSession = () => {
  const [currentSessionId, setCurrentSessionId] = useState<string | null>(null)
  const { sessions, setSessions, addSession, removeSession } = sessionStore()

  const createSession = useCallback(
    (session: any) => {
      addSession(session)
      setCurrentSessionId(session.id)
      return session
    },
    [addSession]
  )

  const deleteSession = useCallback(
    (id: string) => {
      removeSession(id)
      if (currentSessionId === id) {
        setCurrentSessionId(null)
      }
    },
    [currentSessionId, removeSession]
  )

  const switchSession = useCallback((id: string) => {
    setCurrentSessionId(id)
  }, [])

  const getCurrentSession = useCallback(() => {
    return sessions.find((s) => s.id === currentSessionId)
  }, [sessions, currentSessionId])

  return {
    sessions,
    currentSessionId,
    currentSession: getCurrentSession(),
    createSession,
    deleteSession,
    switchSession,
    setSessions,
  }
}
