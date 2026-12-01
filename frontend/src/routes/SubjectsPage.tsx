import React from 'react'
import { Link } from 'react-router-dom'
import { BookOpen, Sparkles, ArrowRight } from 'lucide-react'

export function SubjectsPage() {
  const subjects = [
    { subject_id: 'python', title: 'Python Programming', description: 'Master assignment, mutable objects, functions, OOP, and iterators.', topicsCount: 10 },
    { subject_id: 'sql', title: 'Structured Query Language (SQL)', description: 'Master SELECT filtering, aggregation, JOINs, subqueries, and window functions.', topicsCount: 10 },
    { subject_id: 'machine_learning', title: 'Machine Learning', description: 'Master supervised learning, regression, decision trees, evaluation metrics, and gradient descent.', topicsCount: 10 },
  ]

  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900">Curriculum & Subjects</h1>
        <p className="text-slate-600 mt-1">Select a subject to explore topics and begin your voice or text assessment.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {subjects.map((sub) => (
          <div key={sub.subject_id} className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex flex-col justify-between">
            <div>
              <div className="w-12 h-12 rounded-xl bg-teal-50 text-teal-600 flex items-center justify-center font-bold text-lg mb-4">
                {sub.subject_id.substring(0, 2).toUpperCase()}
              </div>
              <h3 className="font-bold text-xl text-slate-900 mb-2">{sub.title}</h3>
              <p className="text-slate-600 text-sm mb-6">{sub.description}</p>
            </div>
            <div className="pt-4 border-t border-slate-100 flex items-center justify-between">
              <span className="text-xs font-semibold text-slate-500">{sub.topicsCount} Topics</span>
              <button onClick={() => alert(`Starting session for ${sub.title}`)} className="bg-teal-600 hover:bg-teal-700 text-white text-sm font-semibold px-4 py-2 rounded-xl flex items-center gap-1.5 transition">
                Start Session <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
