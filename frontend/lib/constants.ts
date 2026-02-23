export const ApiEndpoints = {
  // Sessions
  SESSIONS: '/sessions',
  SESSION_BY_ID: (id: string) => `/sessions/${id}`,

  // Videos
  PROCESS_VIDEO: '/videos/process-video',

  // PDFs
  PROCESS_PDF: '/pdfs/process-pdf',

  // Flashcards
  FLASHCARDS: '/flashcards',
  FLASHCARD_BY_ID: (id: string) => `/flashcards/${id}`,
  GENERATE_FLASHCARDS: '/flashcards/generate',

  // Quiz
  QUIZ: '/quiz',
  SUBMIT_QUIZ: '/quiz/submit',

  // Chat
  CHAT: '/chat',
  CHAT_HISTORY: '/chat/history',
  CLEAR_CHAT: '/chat/clear',
} as const

export const APP_CONFIG = {
  APP_NAME: 'Cognify Labs',
  APP_DESCRIPTION: 'AI-powered learning platform',
  APP_URL: process.env.NEXT_PUBLIC_APP_URL || 'http://localhost:3000',
  API_URL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1',
  MAX_FILE_SIZE: 50 * 1024 * 1024, // 50MB
} as const

export const THEME = {
  colors: {
    primary: '#020817',
    secondary: '#1e3a5f',
    accent: '#3b82f6',
    success: '#10b981',
    warning: '#f59e0b',
    error: '#ef4444',
  },
}
