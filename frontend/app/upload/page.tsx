'use client'

import { useState } from 'react'
import Link from 'next/link'

export default function Upload() {
  const [uploadType, setUploadType] = useState<'video' | 'pdf'>('video')
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState('')
  const [response, setResponse] = useState<any>(null)
  const [selectedFlashcards, setSelectedFlashcards] = useState(15)
  const [selectedQuizQuestions, setSelectedQuizQuestions] = useState(8)

  const handleVideoSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!url.trim()) {
      setMessage('Please enter a valid YouTube URL')
      return
    }

    try {
      setLoading(true)
      setMessage('Processing video...')
      setResponse(null)
      
      const res = await fetch('http://localhost:4001/api/v1/videos/process-video', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url: url.trim() })
      })
      
      const data = await res.json()
      
      if (res.ok && !data.error) {
        setMessage('Video processing started successfully!')
        setResponse(data)
        setUrl('')
      } else {
        setMessage(data.message || 'Error processing video')
      }
    } catch (error) {
      setMessage('Error: Could not connect to backend. Make sure backend is running on port 8000')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-12">
      <div className="max-w-2xl mx-auto px-4">
        <h1 className="text-4xl font-bold text-white mb-2 text-center">Create New Session</h1>
        <p className="text-slate-400 text-center mb-8">Upload a YouTube video or PDF to generate flashcards and quizzes</p>

        <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
          {/* Type Selection */}
          <div className="flex gap-4 mb-8">
            <button
              onClick={() => setUploadType('video')}
              className={`flex-1 py-3 px-4 rounded-lg font-semibold transition-all ${
                uploadType === 'video'
                  ? 'bg-blue-600 text-white'
                  : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
              }`}
            >
              Video - YouTube Link
            </button>
            <button
              onClick={() => setUploadType('pdf')}
              className={`flex-1 py-3 px-4 rounded-lg font-semibold transition-all ${
                uploadType === 'pdf'
                  ? 'bg-blue-600 text-white'
                  : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
              }`}
            >
              PDF Document
            </button>
          </div>

          {/* Forms */}
          {uploadType === 'video' ? (
            <form onSubmit={handleVideoSubmit} className="space-y-6">
              <div>
                <label className="block text-white font-semibold mb-2">YouTube URL</label>
                <input
                  type="url"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  placeholder="https://www.youtube.com/watch?v=..."
                  className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white placeholder-slate-400 focus:outline-none focus:border-blue-500"
                  disabled={loading}
                />
              </div>

              {message && (
                <div className={`px-4 py-3 rounded text-sm ${
                  message.includes('successfully') || message.includes('started')
                    ? 'bg-green-900 border border-green-700 text-green-100' 
                    : 'bg-blue-900 border border-blue-700 text-blue-100'
                }`}>
                  {message}
                </div>
              )}

              {response && (
                <div className="space-y-4">
                  <div className="bg-slate-700 rounded-lg p-4 space-y-2 text-slate-100 text-sm">
                    <p><strong>Session ID:</strong> {response.session_id}</p>
                    <p><strong>Status:</strong> <span className={response.status === 'processing' ? 'text-yellow-400' : 'text-green-400'}>{response.status}</span></p>
                    <p><strong>Flashcards Available:</strong> {response.flashcards_generated}</p>
                    <p><strong>Quiz Questions Available:</strong> {response.quiz_questions}</p>
                  </div>

                  {/* Show options and buttons only when processing is complete */}
                  {response.status === 'processed' && (
                    <div className="bg-slate-700 rounded-lg p-6 space-y-4">
                      <h3 className="text-white font-bold mb-4">Customize Your Study Session</h3>
                      
                      <div className="grid grid-cols-2 gap-4">
                        {/* Flashcard Selection */}
                        <div>
                          <label className="block text-slate-300 text-sm font-semibold mb-2">
                            Number of Flashcards
                          </label>
                          <select
                            value={selectedFlashcards}
                            onChange={(e) => setSelectedFlashcards(Math.min(parseInt(e.target.value), response.flashcards_generated))}
                            className="w-full px-3 py-2 bg-slate-600 border border-slate-500 rounded text-white focus:outline-none focus:border-blue-500"
                          >
                            {Array.from({ length: Math.min(response.flashcards_generated, 20) }, (_, i) => i + 1).map(num => (
                              <option key={num} value={num}>{num}</option>
                            ))}
                          </select>
                          <p className="text-xs text-slate-400 mt-1">Max: {response.flashcards_generated}</p>
                        </div>

                        {/* Quiz Selection */}
                        <div>
                          <label className="block text-slate-300 text-sm font-semibold mb-2">
                            Number of Quiz Questions
                          </label>
                          <select
                            value={selectedQuizQuestions}
                            onChange={(e) => setSelectedQuizQuestions(Math.min(parseInt(e.target.value), response.quiz_questions))}
                            className="w-full px-3 py-2 bg-slate-600 border border-slate-500 rounded text-white focus:outline-none focus:border-blue-500"
                          >
                            {Array.from({ length: Math.min(response.quiz_questions, 20) }, (_, i) => i + 1).map(num => (
                              <option key={num} value={num}>{num}</option>
                            ))}
                          </select>
                          <p className="text-xs text-slate-400 mt-1">Max: {response.quiz_questions}</p>
                        </div>
                      </div>

                      {/* Access Buttons */}
                      <div className="grid grid-cols-2 gap-3 mt-6">
                        <Link
                          href={`/flashcards?session_id=${response.session_id}&count=${selectedFlashcards}`}
                          className="block px-4 py-3 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-lg text-center transition-colors"
                        >
                          View Flashcards
                        </Link>
                        <Link
                          href={`/quiz?session_id=${response.session_id}&count=${selectedQuizQuestions}`}
                          className="block px-4 py-3 bg-purple-600 hover:bg-purple-700 text-white font-semibold rounded-lg text-center transition-colors"
                        >
                          Start Quiz
                        </Link>
                      </div>
                    </div>
                  )}

                  {/* Show message while processing */}
                  {response.status === 'processing' && (
                    <div className="bg-yellow-900 border border-yellow-700 text-yellow-100 px-4 py-3 rounded text-sm">
                      Processing in progress... Please wait for it to complete before accessing flashcards and quiz.
                    </div>
                  )}
                </div>
              )}

              <button
                type="submit"
                disabled={loading}
                className="w-full px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg disabled:opacity-50 transition-colors"
              >
                {loading ? 'Processing...' : 'Process Video'}
              </button>
            </form>
          ) : (
            <form onSubmit={(e) => e.preventDefault()} className="space-y-6">
              <div>
                <label className="block text-white font-semibold mb-2">Upload PDF</label>
                <div className="border-2 border-dashed border-slate-600 rounded-lg p-8 text-center hover:border-blue-500 transition-colors cursor-pointer">
                  <p className="text-slate-300 mb-2">Click to select or drag and drop</p>
                  <p className="text-slate-500 text-sm">PDF files only (Max 50MB)</p>
                </div>
              </div>

              <button
                type="submit"
                className="w-full px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors"
              >
                Process PDF
              </button>
            </form>
          )}
        </div>
      </div>
    </div>
  )
}
