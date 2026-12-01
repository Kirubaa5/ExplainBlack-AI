import React from 'react'
import { Clock, CheckCircle2 } from 'lucide-react'

export function ReviewsPage() {
  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900">Adaptive Memory & Review Centre</h1>
        <p className="text-slate-600 mt-1">Spaced repetition schedule based on the [1, 3, 7, 14, 30] interval algorithm.</p>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
        <h3 className="font-bold text-lg text-slate-900">Due Reviews</h3>
        <p className="text-slate-500 text-sm">No reviews currently due. Your memory retention is at 88.5%.</p>
      </div>
    </div>
  )
}
