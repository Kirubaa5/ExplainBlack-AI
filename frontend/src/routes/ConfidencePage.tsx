import React from 'react'
import { Brain, Sparkles } from 'lucide-react'

export function ConfidencePage() {
  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900">Confidence Calibration</h1>
        <p className="text-slate-600 mt-1">Detect and bridge the illusion of understanding by comparing self-confidence with performance.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Mean Signed Error</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">+1.2%</h3>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Mean Absolute Error</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">6.8%</h3>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Calibration Status</p>
          <h3 className="text-3xl font-bold text-emerald-600 mt-2">Aligned</h3>
        </div>
      </div>
    </div>
  )
}
