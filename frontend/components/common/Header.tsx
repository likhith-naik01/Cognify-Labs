import Link from 'next/link'

export default function Header() {
  return (
    <header className="bg-slate-900 border-b border-slate-800">
      <nav className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
        <div className="flex justify-between items-center">
          <Link href="/" className="text-2xl font-bold text-blue-500 hover:text-blue-400 transition-colors">
            Cognify Labs
          </Link>

          <div className="hidden md:flex items-center gap-8">
            <Link href="/dashboard" className="text-slate-300 hover:text-white transition-colors">
              Dashboard
            </Link>
            <Link href="/upload" className="text-slate-300 hover:text-white transition-colors">
              Upload
            </Link>
            <Link href="/flashcards" className="text-slate-300 hover:text-white transition-colors">
              Flashcards
            </Link>
            <Link href="/quiz" className="text-slate-300 hover:text-white transition-colors">
              Quiz
            </Link>
            <Link href="/chat" className="text-slate-300 hover:text-white transition-colors">
              Chat
            </Link>
          </div>

          <button className="btn-primary hidden md:block">Sign In</button>
        </div>
      </nav>
    </header>
  )
}
