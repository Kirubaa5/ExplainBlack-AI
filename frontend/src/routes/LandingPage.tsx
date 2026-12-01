import React from 'react'
import { Link } from 'react-router-dom'
import { BookOpen, Mic, Brain, ShieldCheck, Sparkles, ArrowRight } from 'lucide-react'

export function LandingPage() {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 flex flex-col">
      <header className="border-b bg-white">
        <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2 font-bold text-xl text-teal-700">
            <Brain className="w-6 h-6" />
            <span>ExplainBack AI</span>
          </div>
          <div className="flex items-center gap-4">
            <Link to="/app/dashboard" className="text-sm font-medium text-slate-600 hover:text-slate-900">Sign In</Link>
            <Link to="/app/dashboard" className="bg-teal-600 hover:bg-teal-700 text-white text-sm font-medium px-4 py-2 rounded-lg transition">Get Started</Link>
          </div>
        </div>
      </header>

      <main className="flex-1 flex flex-col items-center justify-center px-6 py-20 text-center">
        <div className="inline-flex items-center gap-2 bg-teal-50 text-teal-700 text-xs font-semibold px-3 py-1 rounded-full mb-6">
          <Sparkles className="w-3.5 h-3.5" />
          <span>Feynman Technique Powered by AI & Voice</span>
        </div>
        <h1 className="text-5xl font-extrabold tracking-tight max-w-3xl mb-6">
          Learn it. Explain it. Apply it. <span className="text-teal-600">Master it.</span>
        </h1>
        <p className="text-lg text-slate-600 max-w-2xl mb-10">
          ExplainBack AI combines voice-first adaptive conversation, illusion of understanding detection, knowledge gap mapping, and real-world challenges to guarantee deep comprehension.
        </p>
        <div className="flex gap-4">
          <Link to="/app/dashboard" className="bg-teal-600 hover:bg-teal-700 text-white font-semibold px-6 py-3 rounded-xl flex items-center gap-2 shadow-lg shadow-teal-600/20 transition">
            Start Learning Now <ArrowRight className="w-4 h-4" />
          </Link>
          <Link to="/app/subjects" className="bg-white hover:bg-slate-100 border border-slate-200 font-semibold px-6 py-3 rounded-xl transition">
            Explore Curriculum
          </Link>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mt-24 text-left">
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <div className="w-10 h-10 rounded-xl bg-teal-50 text-teal-600 flex items-center justify-center mb-4">
              <Mic className="w-5 h-5" />
            </div>
            <h3 className="font-bold text-lg mb-2">Voice-First Viva</h3>
            <p className="text-slate-600 text-sm">Speak your explanations naturally with Whisper STT and natural AI speech synthesis.</p>
          </div>
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <div className="w-10 h-10 rounded-xl bg-teal-50 text-teal-600 flex items-center justify-center mb-4">
              <Brain className="w-5 h-5" />
            </div>
            <h3 className="font-bold text-lg mb-2">Knowledge Gap Mapping</h3>
            <p className="text-slate-600 text-sm">Target root misconceptions across prerequisite directed acyclic graphs automatically.</p>
          </div>
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <div className="w-10 h-10 rounded-xl bg-teal-50 text-teal-600 flex items-center justify-center mb-4">
              <ShieldCheck className="w-5 h-5" />
            </div>
            <h3 className="font-bold text-lg mb-2">Confidence Calibration</h3>
            <p className="text-slate-600 text-sm">Detect and bridge the illusion of understanding by comparing self-confidence with performance.</p>
          </div>
        </div>
      </main>
    </div>
  )
}
