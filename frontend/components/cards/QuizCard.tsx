'use client'

interface QuizQuestion {
  id: string
  question: string
  options: string[]
}

interface QuizCardProps {
  question: QuizQuestion
  selectedAnswer: number | undefined
  onSelectAnswer: (index: number) => void
}

export default function QuizCard({ question, selectedAnswer, onSelectAnswer }: QuizCardProps) {
  return (
    <div className="card">
      <h2 className="text-2xl font-semibold text-white mb-8">{question.question}</h2>

      <div className="space-y-4">
        {question.options.map((option, index) => (
          <button
            key={index}
            onClick={() => onSelectAnswer(index)}
            className={`
              w-full p-4 text-left rounded-lg border-2 transition-all
              ${
                selectedAnswer === index
                  ? 'border-blue-500 bg-blue-600/20 text-white'
                  : 'border-slate-600 bg-slate-700/50 text-slate-300 hover:border-slate-500'
              }
            `}
          >
            <div className="flex items-center gap-3">
              <div
                className={`
                  w-6 h-6 rounded-full border-2 flex items-center justify-center
                  ${
                    selectedAnswer === index
                      ? 'border-blue-500 bg-blue-500'
                      : 'border-slate-500'
                  }
                `}
              >
                {selectedAnswer === index && <span className="text-white text-sm">OK</span>}
              </div>
              <span>{option}</span>
            </div>
          </button>
        ))}
      </div>
    </div>
  )
}
