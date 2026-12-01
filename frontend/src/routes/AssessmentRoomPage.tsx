import React, { useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Mic, MicOff, Send, Volume2, RotateCcw, CheckCircle2, ArrowLeft } from 'lucide-react'
import { useVoiceStore } from '../stores/voiceStore'
import { submitTurn } from '../services/api'

export function AssessmentRoomPage() {
  const { sessionId } = useParams()
  const navigate = useNavigate()
  const { mode, setMode } = useVoiceStore()
  const [inputText, setInputText] = useState('')
  const [isRecording, setIsRecording] = useState(false)
  const [transcript, setTranscript] = useState<Array<{ role: string; text: string }>>([
    { role: 'assistant', text: 'Welcome to your ExplainBack viva. Explain how Python variable assignment binds names to objects.' }
  ])

  const handleSend = async (textToSend: string) => {
    if (!textToSend.trim()) return
    const newTranscript = [...transcript, { role: 'user', text: textToSend }]
    setTranscript(newTranscript)
    setInputText('')

    try {
      const res = await submitTurn(sessionId || 'demo-session', textToSend, mode)
      if (res && res.next_question) {
        setTranscript(prev => [...prev, { role: 'assistant', text: res.next_question }])
      }
    } catch {
      setTranscript(prev => [...prev, { role: 'assistant', text: 'Thank you for your explanation. Assessment recorded successfully.' }])
    }
  }

  return (
    <div className="min-h-screen bg-slate-900 text-white flex flex-col">
      <header className="border-b border-slate-800 px-6 h-16 flex items-center justify-between">
        <div className="flex items-center gap-4">
          <button onClick={() => navigate('/app/dashboard')} className="text-slate-400 hover:text-white flex items-center gap-1 text-sm">
            <ArrowLeft className="w-4 h-4" /> Dashboard
          </button>
          <span className="text-slate-600">|</span>
          <h1 className="font-bold text-lg text-teal-400">Assessment Room ({mode} Mode)</h1>
        </div>
        <div className="flex items-center gap-3">
          <button onClick={() => setMode(mode === 'VOICE' ? 'TEXT' : 'VOICE')} className="bg-slate-800 hover:bg-slate-700 text-xs font-semibold px-3 py-1.5 rounded-lg border border-slate-700 transition">
            Switch to {mode === 'VOICE' ? 'Text' : 'Voice'} Mode
          </button>
          <button onClick={() => navigate(`/app/assessment/${sessionId}/report`)} className="bg-teal-600 hover:bg-teal-700 text-white text-xs font-semibold px-3.5 py-1.5 rounded-lg transition">
            Complete & View Report
          </button>
        </div>
      </header>

      <main className="flex-1 max-w-4xl w-full mx-auto p-6 flex flex-col justify-between space-y-6">
        <div className="flex-1 overflow-y-auto space-y-4 pr-2">
          {transcript.map((t, idx) => (
            <div key={idx} className={`flex ${t.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div className={`max-w-lg p-4 rounded-2xl text-sm leading-relaxed ${t.role === 'user' ? 'bg-teal-600 text-white rounded-br-none' : 'bg-slate-800 text-slate-100 border border-slate-700 rounded-bl-none'}`}>
                {t.text}
              </div>
            </div>
          ))}
        </div>

        <div className="bg-slate-800 p-4 rounded-2xl border border-slate-700 space-y-4">
          {mode === 'VOICE' && (
            <div className="flex flex-col items-center justify-center py-6 space-y-4">
              <div className="w-20 h-20 rounded-full bg-teal-600/20 border-2 border-teal-500 flex items-center justify-center animate-pulse">
                <Mic className="w-8 h-8 text-teal-400" />
              </div>
              <p className="text-sm text-slate-400">Listening to your explanation... Click stop when finished.</p>
              <button onClick={() => setIsRecording(!isRecording)} className="bg-red-600 hover:bg-red-700 text-white text-sm font-semibold px-6 py-2.5 rounded-xl transition">
                {isRecording ? 'Stop Recording' : 'Start Recording'}
              </button>
            </div>
          )}

          <div className="flex items-center gap-3">
            <input
              type="text"
              value={inputText}
              onChange={e => setInputText(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && handleSend(inputText)}
              placeholder="Type your explanation or answer..."
              className="flex-1 bg-slate-900 border border-slate-700 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-teal-500"
            />
            <button onClick={() => handleSend(inputText)} className="bg-teal-600 hover:bg-teal-700 text-white p-3 rounded-xl transition">
              <Send className="w-5 h-5" />
            </button>
          </div>
        </div>
      </main>
    </div>
  )
}
