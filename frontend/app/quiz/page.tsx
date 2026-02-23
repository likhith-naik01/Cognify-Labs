'use client'

import { useState } from 'react'

export default function Quiz() {
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [answers, setAnswers] = useState<Record<number, number>>({})
  const [score, setScore] = useState<number | null>(null)
'use client'

import { useState, useEffect } from 'react'
import { useSearchParams } from 'next/navigation'

interface QuizQuestion {
  id: string
  question: string
  options: string[]
}

export default function Quiz() {
  const searchParams = useSearchParams()
  const sessionId = searchParams.get('session_id')
  const countParam = searchParams.get('count')
  const count = countParam ? parseInt(countParam, 10) : 5

  const [questions, setQuestions] = useState<QuizQuestion[]>([])
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [answers, setAnswers] = useState<Record<number, number>>({})
  const [score, setScore] = useState<number | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchQuiz = async () => {
      if (!sessionId) return
      setLoading(true)
      setError(null)
      try {
        const res = await fetch(`http://localhost:4001/api/v1/quiz/${sessionId}`)
        const data = await res.json()
        if (res.ok) {
          const qs = data.data || []
          setQuestions(qs.slice(0, count))
        } else {
          setError(data.detail || 'Failed to load quiz')
        }
      } catch (e: any) {
        setError('Could not connect to backend')
      } finally {
        setLoading(false)
      }
    }

    fetchQuiz()
  }, [sessionId, count])

  const handleAnswer = (optionIndex: number) => {
    setAnswers({ ...answers, [currentQuestion]: optionIndex })
  }

  const handleNext = () => {
    if (currentQuestion < questions.length - 1) setCurrentQuestion(currentQuestion + 1)
  }

  const handlePrev = () => {
    if (currentQuestion > 0) setCurrentQuestion(currentQuestion - 1)
  }

  const handleSubmit = () => {
    let correctCount = 0
    questions.forEach((q, idx) => {
      // We don't have correct answers on the client; this will just compute a naive score if any
      // Real scoring is server-side. Here we simply mark as submitted.
      if (answers[idx] !== undefined) correctCount++
    })
    const scorePercentage = (correctCount / questions.length) * 100
    setScore(scorePercentage)
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-12">
        <div className="max-w-2xl mx-auto px-4 text-center text-slate-300">Loading quiz...</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-12">
        <div className="max-w-2xl mx-auto px-4 text-center text-red-400">{error}</div>
      </div>
    )
  }

  if (score !== null) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-12">
        <div className="max-w-2xl mx-auto px-4">
          <h1 className="text-4xl font-bold text-white mb-2">Quiz Results</h1>
          <p className="text-slate-400">Your score: {score}%</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-12">
      <div className="max-w-2xl mx-auto px-4">
        <h1 className="text-4xl font-bold text-white mb-2">Quiz</h1>
        <p className="text-slate-400 mb-8">Test your knowledge</p>

        {questions.length === 0 ? (
          <div className="text-center text-slate-300">No quiz questions available</div>
        ) : (
          <div className="bg-slate-800 rounded-lg p-6">
            <h2 className="text-xl font-semibold text-white mb-4">{questions[currentQuestion].question}</h2>
            <div className="space-y-3">
              {questions[currentQuestion].options.map((opt, idx) => (
                <button
                  key={idx}
                  onClick={() => handleAnswer(idx)}
                  className={`w-full text-left px-4 py-3 rounded-lg ${answers[currentQuestion] === idx ? 'bg-blue-600 text-white' : 'bg-slate-700 text-slate-300'}`}
                >
                  {opt}
                </button>
              ))}
            </div>

            <div className="flex justify-between mt-6">
              <button onClick={handlePrev} className="px-4 py-2 bg-slate-700 hover:bg-slate-600 rounded">Previous</button>
              {currentQuestion < questions.length - 1 ? (
                <button onClick={handleNext} className="px-4 py-2 bg-blue-600 hover:bg-blue-700 rounded">Next</button>
              ) : (
                <button onClick={handleSubmit} className="px-4 py-2 bg-green-600 hover:bg-green-700 rounded">Submit</button>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
          </div>
        </div>

        <div className="flex justify-between gap-4">
          <button
            onClick={handlePrev}
            disabled={currentQuestion === 0}
            className="px-6 py-2 bg-slate-700 hover:bg-slate-600 text-white font-semibold rounded-lg disabled:opacity-50 transition-colors"
          >
            ← Previous
          </button>

          {currentQuestion < quiz.questions.length - 1 ? (
            <button
              onClick={handleNext}
              className="px-6 py-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors"
            >
              Next →
            </button>
          ) : (
            <button
              onClick={handleSubmit}
              className="px-6 py-2 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-lg transition-colors"
            >
              Submit Quiz
            </button>
          )}
        </div>
      </div>
    </div>
  )
}
