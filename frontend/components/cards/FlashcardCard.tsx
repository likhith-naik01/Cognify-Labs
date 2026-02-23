'use client'

import { useState } from 'react'

interface FlashcardCardProps {
  card: {
    id: string
    question: string
    answer: string
    difficulty?: string
  }
}

export default function FlashcardCard({ card }: FlashcardCardProps) {
  const [isFlipped, setIsFlipped] = useState(false)

  return (
    <div
      onClick={() => setIsFlipped(!isFlipped)}
      className="cursor-pointer h-64 transition-all duration-300 transform hover:scale-105"
    >
      <div
        className={`
          w-full h-full p-6 rounded-lg border border-slate-700 flex items-center justify-center
          transition-all duration-300 ${
            isFlipped
              ? 'bg-gradient-to-br from-yellow-600 to-yellow-700'
              : 'bg-gradient-to-br from-blue-600 to-blue-700'
          }
        `}
      >
        <div className="text-center">
          <p className="text-sm text-white/50 mb-2">{isFlipped ? 'Answer' : 'Question'}</p>
          <p className="text-white text-lg font-semibold">
            {isFlipped ? card.answer : card.question}
          </p>
          <p className="text-white/50 text-xs mt-4">Click to flip</p>
        </div>
      </div>
    </div>
  )
}
