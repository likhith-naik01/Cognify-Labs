import Link from 'next/link'

export default function Hero() {
  return (
    <section className="min-h-screen bg-gradient-to-b from-slate-900 via-blue-900 to-slate-950 flex items-center relative overflow-hidden py-20">
      {/* Background elements */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute top-0 right-0 w-96 h-96 bg-blue-500/10 rounded-full blur-3xl"></div>
        <div className="absolute bottom-0 left-0 w-96 h-96 bg-blue-500/5 rounded-full blur-3xl"></div>
      </div>

      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <div className="mb-8">
          <span className="badge">AI-Powered Learning</span>
        </div>

        <h1 className="text-5xl md:text-7xl font-bold text-white mb-6 leading-tight">
          Learn Smarter with <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-blue-600">Cognify Labs</span>
        </h1>

        <p className="text-xl text-slate-300 mb-12 max-w-3xl mx-auto">
          Transform your YouTube videos and PDF documents into interactive flashcards, engaging quizzes, and intelligent conversations powered by advanced AI.
        </p>

        <div className="flex flex-col sm:flex-row gap-6 justify-center mb-16">
          <Link href="/upload" className="btn-primary px-8 py-4 text-lg">
            Get Started
          </Link>
          <button className="btn-secondary px-8 py-4 text-lg">
            Learn More
          </button>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-3 gap-8 max-w-2xl mx-auto">
          <div>
            <p className="text-4xl font-bold text-blue-400">10k+</p>
            <p className="text-slate-400">Active Users</p>
          </div>
          <div>
            <p className="text-4xl font-bold text-blue-400">50k+</p>
            <p className="text-slate-400">Study Sessions</p>
          </div>
          <div>
            <p className="text-4xl font-bold text-blue-400">100k+</p>
            <p className="text-slate-400">Questions Generated</p>
          </div>
        </div>
      </div>
    </section>
  )
}
