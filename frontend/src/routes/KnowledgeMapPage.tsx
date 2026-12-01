import React from 'react'
import { useParams } from 'react-router-dom'
import { Brain } from 'lucide-react'

export function KnowledgeMapPage() {
  const { topicId } = useParams()

  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900">Knowledge Gap Map</h1>
        <p className="text-slate-600 mt-1">Directed acyclic graph of prerequisites for topic: {topicId || 'python.variables'}</p>
      </div>

      <div className="bg-white p-12 rounded-2xl border border-slate-200 shadow-sm flex flex-col items-center justify-center text-center h-96">
        <Brain className="w-16 h-16 text-teal-600 mb-4 animate-bounce" />
        <h3 className="text-xl font-bold text-slate-900 mb-2">Interactive React Flow Graph</h3>
        <p className="text-slate-600 text-sm max-w-md">Prerequisite nodes linked to dependent concepts with confirmed gap analysis and automated remedial learning paths.</p>
      </div>
    </div>
  )
}
