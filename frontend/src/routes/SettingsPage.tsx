import React from 'react'

export function SettingsPage() {
  return (
    <div className="p-8 max-w-4xl mx-auto space-y-8">
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900">Student Settings & Preferences</h1>
        <p className="text-slate-600 mt-1">Manage profile, voice interaction defaults, and privacy preferences.</p>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-6">
        <h3 className="font-bold text-lg text-slate-900">Preferences</h3>
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-1">Preferred Interaction Mode</label>
            <select className="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-sm">
              <option value="HYBRID">Hybrid (Voice + Text)</option>
              <option value="VOICE">Voice-First</option>
              <option value="TEXT">Text-Only</option>
            </select>
          </div>
        </div>
      </div>
    </div>
  )
}
