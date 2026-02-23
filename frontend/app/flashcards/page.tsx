'use client'

import { useState, useEffect } from 'react'
import { useSearchParams } from 'next/navigation'

export default function Flashcards() {
  const searchParams = useSearchParams()
  const sessionId = searchParams.get('session_id')
  const countParam = searchParams.get('count')
  const count = countParam ? parseInt(countParam, 10) : 10

  const [flashcards, setFlashcards] = useState<any[]>([])
  const [filter, setFilter] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchFlashcards = async () => {
      if (!sessionId) return
      setLoading(true)
      setError(null)
      try {
        const res = await fetch(`http://localhost:4001/api/v1/flashcards/${sessionId}?skip=0&limit=${count}`)
        const data = await res.json()
        if (res.ok) {
          setFlashcards(data.data || [])
        } else {
          setError(data.detail || 'Failed to load flashcards')
        }
      } catch (e: any) {
        setError('Could not connect to backend')
      } finally {
        setLoading(false)
      }
    }

    fetchFlashcards()
  }, [sessionId, count])

  const filtered = flashcards.filter((card: any) =>
    card.question.toLowerCase().includes(filter.toLowerCase()) ||
    card.answer.toLowerCase().includes(filter.toLowerCase())
  )

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-12">
      <div className="max-w-7xl mx-auto px-4">
        <h1 className="text-4xl font-bold text-white mb-2">Flashcards</h1>
        <p className="text-slate-400 mb-8">Study your flashcards and reinforce your learning</p>

        <div className="mb-8">
          <input
            type="text"
            placeholder="Search flashcards..."
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white placeholder-slate-400 focus:outline-none focus:border-blue-500"
          />
        </div>

        {loading && <div className="text-center text-slate-300">Loading flashcards...</div>}
        {error && <div className="text-center text-red-400">{error}</div>}

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filtered.length > 0 ? (
            filtered.map((card: any) => (
              <div key={card.id} className="bg-slate-700 rounded-lg p-6 hover:bg-slate-600 transition-colors cursor-pointer">
                <p className="text-xs text-blue-400 mb-2">{card.topic}</p>
                <h3 className="text-white font-semibold mb-4">{card.question}</h3>
                <p className="text-slate-300">{card.answer}</p>
              </div>
            ))
          ) : (
            !loading && (
              <div className="col-span-full text-center py-16">
                <p className="text-slate-400 text-lg mb-4">No flashcards found</p>
                <p className="text-slate-500">Upload content to generate flashcards</p>
              </div>
            )
          )}
        </div>
      </div>
    </div>
  )
}
