import Link from 'next/link'

export default function CTA() {
  return (
    <section className="bg-gradient-to-r from-blue-600 to-blue-800 py-20">
      <div className="max-w-4xl mx-auto px-4 text-center">
        <h2 className="text-4xl font-bold text-white mb-6">Ready to Transform Your Learning?</h2>
        <p className="text-xl text-blue-100 mb-10">
          Start converting your study materials into interactive learning tools today. No credit card required.
        </p>
        <Link href="/upload" className="inline-block px-8 py-4 bg-white text-blue-600 font-semibold rounded-lg hover:bg-blue-50 transition-colors">
          Start Learning Now →
        </Link>
      </div>
    </section>
  )
}
