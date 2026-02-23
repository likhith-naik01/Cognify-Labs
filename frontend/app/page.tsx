import Link from 'next/link'

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-950 py-20">
      <div className="max-w-7xl mx-auto px-4 text-center">
        <h1 className="text-6xl font-bold text-white mb-6">Cognify Labs</h1>
        <p className="text-2xl text-slate-300 mb-12">AI-Powered Learning Platform</p>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
          <div className="bg-slate-800 p-8 rounded-lg border border-slate-700">
            <div className="text-4xl mb-4">Video</div>
            <h3 className="text-xl font-bold text-white mb-2">YouTube Videos</h3>
            <p className="text-slate-400">Convert any YouTube video into study materials</p>
          </div>
          
          <div className="bg-slate-800 p-8 rounded-lg border border-slate-700">
            <div className="text-4xl mb-4">PDF</div>
            <h3 className="text-xl font-bold text-white mb-2">PDF Documents</h3>
            <p className="text-slate-400">Upload PDFs and generate flashcards instantly</p>
          </div>
          
          <div className="bg-slate-800 p-8 rounded-lg border border-slate-700">
            <div className="text-4xl mb-4">Chat</div>
            <h3 className="text-xl font-bold text-white mb-2">AI Chat</h3>
            <p className="text-slate-400">Ask questions about your learning content</p>
          </div>
        </div>

        <div className="space-y-4">
          <Link href="/upload" className="inline-block px-8 py-4 bg-blue-600 hover:bg-blue-700 text-white font-bold rounded-lg transition-colors">
            Get Started
          </Link>
        </div>

        <div className="mt-16 p-8 bg-slate-800 rounded-lg border border-slate-700">
          <h2 className="text-2xl font-bold text-white mb-4">API Status</h2>
          <div className="space-y-2 text-left">
            <p className="text-green-400">Backend: http://localhost:4001</p>
            <p className="text-green-400">API: http://localhost:4001/api/v1</p>
            <p className="text-slate-400">Test Endpoint: <code className="bg-slate-900 px-2 py-1 rounded">GET /health</code></p>
          </div>
        </div>
      </div>
    </div>
  )
}
