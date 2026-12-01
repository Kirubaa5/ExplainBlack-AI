import React from 'react'
import { Link } from 'react-router-dom'
import { Brain, CheckCircle2, Clock, Award, ArrowRight, BookOpen, Mic } from 'lucide-react'

export function DashboardPage() {
  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-extrabold text-slate-900">Student Dashboard</h1>
          <p className="text-slate-600 mt-1">Welcome back. Continue your mastery journey.</p>
        </div>
        <Link to="/app/subjects" className="bg-teal-600 hover:bg-teal-700 text-white font-semibold px-4 py-2.5 rounded-xl flex items-center gap-2 transition">
          <BookOpen className="w-4 h-4" /> Start New Topic
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Overall Mastery</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">80.0%</h3>
          <p className="text-xs text-emerald-600 mt-1 flex items-center gap-1">↑ +4.5% this week</p>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Reviews Due</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">0</h3>
          <p className="text-xs text-slate-500 mt-1">Spaced repetition queue clear</p>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Active Sessions</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">1</h3>
          <p className="text-xs text-teal-600 mt-1">Python Variables in progress</p>
        </div>
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <p className="text-sm font-medium text-slate-500">Confidence Calibration</p>
          <h3 className="text-3xl font-bold text-slate-900 mt-2">Aligned</h3>
          <p className="text-xs text-slate-500 mt-1">Mean error: 2.5%</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        <div className="md:col-span-2 bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
          <h3 className="font-bold text-lg text-slate-900">Recent Activity & Progress</h3>
          <div className="space-y-4">
            <div className="flex items-center justify-between p-4 bg-slate-50 rounded-xl border border-slate-100">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-xl bg-teal-100 text-teal-700 flex items-center justify-center font-bold">Py</div>
                <div>
                  <h4 className="font-semibold text-slate-900">Python: Variables & Shared Mutation</h4>
                  <p className="text-xs text-slate-500">Assessed via Voice Mode • Coverage: 100%</p>
                </div>
              </div>
              <span className="bg-emerald-100 text-emerald-800 text-xs font-semibold px-2.5 py-1 rounded-full">Demonstrated</span>
            </div>
            <div className="flex items-center justify-between p-4 bg-slate-50 rounded-xl border border-slate-100">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-xl bg-indigo-100 text-indigo-700 flex items-center justify-center font-bold">SQL</div>
                <div>
                  <h4 className="font-semibold text-slate-900">SQL: SELECT and Filtering WHERE</h4>
                  <p className="text-xs text-slate-500">Assessed via Text Mode • Coverage: 85%</p>
                </div>
              </div>
              <span className="bg-amber-100 text-amber-800 text-xs font-semibold px-2.5 py-1 rounded-full">Partial</span>
            </div>
          </div>
        </div>

        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
          <h3 className="font-bold text-lg text-slate-900">Quick Actions</h3>
          <div className="space-y-3">
            <Link to="/app/subjects" className="w-full flex items-center justify-between p-3.5 bg-slate-50 hover:bg-slate-100 rounded-xl text-sm font-semibold text-slate-700 transition">
              <span className="flex items-center gap-2"><BookOpen className="w-4 h-4 text-teal-600" /> Browse Curriculum</span>
              <ArrowRight className="w-4 h-4 text-slate-400" />
            </Link>
            <Link to="/app/challenges" className="w-full flex items-center justify-between p-3.5 bg-slate-50 hover:bg-slate-100 rounded-xl text-sm font-semibold text-slate-700 transition">
              <span className="flex items-center gap-2"><Award className="w-4 h-4 text-teal-600" /> Practical Challenges</span>
              <ArrowRight className="w-4 h-4 text-slate-400" />
            </Link>
            <Link to="/app/analytics" className="w-full flex items-center justify-between p-3.5 bg-slate-50 hover:bg-slate-100 rounded-xl text-sm font-semibold text-slate-700 transition">
              <span className="flex items-center gap-2"><Brain className="w-4 h-4 text-teal-600" /> Unified Analytics</span>
              <ArrowRight className="w-4 h-4 text-slate-400" />
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}
