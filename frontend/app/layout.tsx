import type { Metadata } from 'next'
import { ReactNode } from 'react'
import './globals.css'

export const metadata: Metadata = {
  title: 'Cognify Labs - AI Learning Platform',
  description: 'Convert YouTube videos and PDFs into interactive flashcards, quizzes, and smart conversations powered by AI.',
}

export default function RootLayout({
  children,
}: {
  children: ReactNode
}) {
  return (
    <html lang="en" className="dark">
      <body className="antialiased bg-gradient-to-b from-slate-900 to-slate-950 text-white min-h-screen flex flex-col">
        {/* Header */}
        <header className="bg-slate-900 border-b border-slate-800 py-6">
          <nav className="max-w-7xl mx-auto px-4 flex justify-between items-center">
            <h1 className="text-2xl font-bold text-blue-500">Cognify Labs</h1>
            <div className="space-x-6 hidden md:flex">
              <a href="/" className="text-slate-300 hover:text-white">Home</a>
              <a href="/dashboard" className="text-slate-300 hover:text-white">Dashboard</a>
              <a href="/upload" className="text-slate-300 hover:text-white">Upload</a>
              <a href="/flashcards" className="text-slate-300 hover:text-white">Flashcards</a>
            </div>
          </nav>
        </header>

        {/* Main Content */}
        <main className="flex-1">
          {children}
        </main>

        {/* Footer */}
        <footer className="bg-slate-900 border-t border-slate-800 py-8 mt-16">
          <div className="max-w-7xl mx-auto px-4 text-center text-slate-500 text-sm">
            <p>© 2024 Cognify Labs. All rights reserved.</p>
          </div>
        </footer>
      </body>
    </html>
  )
}
