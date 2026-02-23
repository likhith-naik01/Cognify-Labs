'use client'

import Link from 'next/link'

export default function Dashboard() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-12">
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-4xl font-bold text-white mb-2">Dashboard</h1>
            <p className="text-slate-400">Manage your learning sessions</p>
          </div>
          <Link href="/upload" className="px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-bold rounded-lg">
            + New Session
          </Link>
        </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-slate-800 rounded-lg border border-slate-700 p-6 hover:border-slate-600 transition-colors">
            <h3 className="text-lg font-semibold text-white mb-2">Getting Started</h3>
            <p className="text-slate-300 mb-4">Upload your first YouTube video or PDF to create learning materials.</p>
            <Link href="/upload" className="text-blue-400 hover:text-blue-300">
              Get Started →
            </Link>
          </div>
          <div className="bg-slate-800 rounded-lg border border-slate-700 p-6 hover:border-slate-600 transition-colors">
            <h3 className="text-lg font-semibold text-white mb-2">Features</h3>
            <p className="text-slate-300">Create flashcards, quizzes, and chat with AI about your content</p>
          </div>

          <div className="bg-slate-800 rounded-lg border border-slate-700 p-6 hover:border-slate-600 transition-colors">
            <h3 className="text-lg font-semibold text-white mb-2">Progress</h3>
            <p className="text-slate-300">Track your learning journey and improve your knowledge</p>
          </div>
        </div>

        <div className="mt-12 bg-slate-800 rounded-lg border border-slate-700 p-8">
          <h2 className="text-2xl font-bold text-white mb-4">API Connection Status</h2>
          <div className="space-y-3">
            <p className="text-green-400">Backend Service: <span className="text-slate-300">http://localhost:4001</span></p>
            <p className="text-green-400">Frontend Service: <span className="text-slate-300">http://localhost:5001</span></p>
            <p className="text-green-400">API Endpoints: <span className="text-slate-300">/api/v1/*</span></p>
          </div>
        </div>
      </div>
    </div>
  )
}
