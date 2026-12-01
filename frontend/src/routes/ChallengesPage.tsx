import React from 'react'
import { Award, ArrowRight } from 'lucide-react'

export function ChallengesPage() {
  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900">Practical Challenges</h1>
        <p className="text-slate-600 mt-1">Real-world scenario-based reasoning, debugging, and code explanation challenges.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex flex-col justify-between">
          <div>
            <span className="bg-teal-100 text-teal-800 text-xs font-semibold px-2.5 py-1 rounded-full">Python • Intermediate</span>
            <h3 className="font-bold text-xl text-slate-900 mt-3 mb-2">Mutable Default Argument Bug</h3>
            <p className="text-slate-600 text-sm mb-6">A developer notices state bleeding across function calls when using def append_item(item, lst=[]). Explain why and refactor.</p>
          </div>
          <button onClick={() => alert('Starting challenge')} className="bg-teal-600 hover:bg-teal-700 text-white font-semibold px-4 py-2.5 rounded-xl flex items-center justify-center gap-2 transition">
            Start Challenge <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  )
}
