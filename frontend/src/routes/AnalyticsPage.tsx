import React from 'react'
import { Brain } from 'lucide-react'

export function AnalyticsPage() {
  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900">Unified Mastery Analytics</h1>
        <p className="text-slate-600 mt-1">Independent multi-dimensional performance tracking across accuracy, coverage, reasoning, application, and retention.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-5 gap-6">
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Accuracy (30%)</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">85.0%</h3>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Coverage (25%)</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">80.0%</h3>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Reasoning (20%)</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">82.0%</h3>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Application (15%)</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">78.0%</h3>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Retention (10%)</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">88.0%</h3>
        </div>
      </div>
    </div>
  )
}
