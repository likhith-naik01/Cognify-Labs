export default function Features() {
  const features = [
    {
      icon: 'Video',
      title: 'YouTube to Study Guide',
      description: 'Extract transcripts from any YouTube video and automatically generate study materials',
    },
    {
      icon: 'PDF',
      title: 'PDF Processing',
      description: 'Upload PDFs and convert them into interactive learning content',
    },
    {
      icon: 'Flashcards',
      title: 'Smart Flashcards',
      description: 'AI-generated flashcards with questions and answers for effective memorization',
    },
    {
      icon: 'Quiz',
      title: 'Interactive Quizzes',
      description: 'Practice with multiple-choice questions and track your progress',
    },
    {
      icon: 'Chat',
      title: 'AI Chat Assistant',
      description: 'Ask questions and get instant answers about your study materials',
    },
    {
      icon: 'Analytics',
      title: 'Analytics Dashboard',
      description: 'Track your learning progress and identify areas for improvement',
    },
  ]

  return (
    <section className="py-20 bg-slate-950">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h2 className="text-4xl font-bold text-white text-center mb-4">Powerful Features</h2>
        <p className="text-xl text-slate-400 text-center mb-16 max-w-2xl mx-auto">
          Everything you need to learn effectively and efficiently
        </p>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, idx) => (
            <div key={idx} className="card">
              <div className="text-4xl mb-4">{feature.icon}</div>
              <h3 className="text-xl font-semibold text-white mb-2">{feature.title}</h3>
              <p className="text-slate-400">{feature.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
