import React from 'react'
import { useParams, Link } from 'react-router-dom'
import { CheckCircle2, XCircle, AlertCircle, Award, ArrowRight, Printer } from 'lucide-react'

export function ReportPage() {
  const { sessionId } = useParams()

  return (
    <div className="p-8 max-w-5xl mx-auto space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-extrabold text-slate-900">Assessment Report</h1>
          <p className="text-slate-600 mt-1">Session ID: {sessionId}</p>
        </div>
        <div className="flex gap-3">
          <button onClick={() => window.print()} className="bg-white hover:bg-slate-100 border border-slate-200 text-slate-700 font-semibold px-4 py-2.5 rounded-xl flex items-center gap-2 transition">
            <Printer className="w-4 h-4" /> Print Report
          </button>
          <Link to="/app/dashboard" className="bg-teal-600 hover:bg-teal-700 text-white font-semibold px-4 py-2.5 rounded-xl transition">
            Return to Dashboard
          </Link>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Coverage Score</p>
          <h3 className="text-4xl font-extrabold text-slate-900 mt-2">100%</h3>
          <p className="text-xs text-emerald-600 mt-1">All required concepts addressed</p>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Accuracy Score</p>
          <h3 className="text-4xl font-extrabold text-slate-900 mt-2">100%</h3>
          <p className="text-xs text-emerald-600 mt-1">Zero contradicted claims</p>
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
        <h3 className="font-bold text-lg text-slate-900">Concept Evaluations</h3>
        <div className="space-y-4">
          <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-100 flex items-start gap-4">
            <CheckCircle2 className="w-5 h-5 text-emerald-600 mt-0.5" />
            <div>
              <h4 className="font-semibold text-emerald-900">python.binding</h4>
              <p className="text-sm text-emerald-700 mt-1">Demonstrated: "Assignment in Python binds a name to an object."</p>
            </div>
          </div>
          <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-100 flex items-start gap-4">
            <CheckCircle2 className="w-5 h-5 text-emerald-600 mt-0.5" />
            <div>
              <h4 className="font-semibold text-emerald-900">python.shared_mutation</h4>
              <p className="text-sm text-emerald-700 mt-1">Demonstrated: "Two names reference the same list and observe mutation."</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
