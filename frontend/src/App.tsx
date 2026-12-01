import React from 'react'
import { BrowserRouter, Routes, Route, Navigate, Link } from 'react-router-dom'
import { LandingPage } from './routes/LandingPage'
import { DashboardPage } from './routes/DashboardPage'
import { SubjectsPage } from './routes/SubjectsPage'
import { AssessmentRoomPage } from './routes/AssessmentRoomPage'
import { ReportPage } from './routes/ReportPage'
import { ConfidencePage } from './routes/ConfidencePage'
import { KnowledgeMapPage } from './routes/KnowledgeMapPage'
import { ChallengesPage } from './routes/ChallengesPage'
import { ReviewsPage } from './routes/ReviewsPage'
import { AnalyticsPage } from './routes/AnalyticsPage'
import { SettingsPage } from './routes/SettingsPage'
import { Brain, LayoutDashboard, BookOpen, Award, Clock, BarChart3, Settings } from 'lucide-react'

function AppLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen bg-slate-50 flex">
      <aside className="w-64 bg-white border-r border-slate-200 flex flex-col justify-between hidden md:flex">
        <div>
          <div className="p-6 border-b border-slate-100 flex items-center gap-2 font-bold text-xl text-teal-700">
            <Brain className="w-6 h-6" />
            <span>ExplainBack AI</span>
          </div>
          <nav className="p-4 space-y-1">
            <Link to="/app/dashboard" className="flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-semibold text-slate-600 hover:bg-slate-50 hover:text-teal-700 transition">
              <LayoutDashboard className="w-4 h-4" /> Dashboard
            </Link>
            <Link to="/app/subjects" className="flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-semibold text-slate-600 hover:bg-slate-50 hover:text-teal-700 transition">
              <BookOpen className="w-4 h-4" /> Curriculum
            </Link>
            <Link to="/app/challenges" className="flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-semibold text-slate-600 hover:bg-slate-50 hover:text-teal-700 transition">
              <Award className="w-4 h-4" /> Challenges
            </Link>
            <Link to="/app/reviews" className="flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-semibold text-slate-600 hover:bg-slate-50 hover:text-teal-700 transition">
              <Clock className="w-4 h-4" /> Reviews
            </Link>
            <Link to="/app/analytics" className="flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-semibold text-slate-600 hover:bg-slate-50 hover:text-teal-700 transition">
              <BarChart3 className="w-4 h-4" /> Analytics
            </Link>
            <Link to="/app/settings" className="flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-semibold text-slate-600 hover:bg-slate-50 hover:text-teal-700 transition">
              <Settings className="w-4 h-4" /> Settings
            </Link>
          </nav>
        </div>
        <div className="p-4 border-t border-slate-100">
          <div className="flex items-center gap-3 px-4 py-2">
            <div className="w-8 h-8 rounded-full bg-teal-600 text-white font-bold flex items-center justify-center text-xs">TS</div>
            <div>
              <p className="text-xs font-bold text-slate-900">Test Student</p>
              <p className="text-[10px] text-slate-500">Student Account</p>
            </div>
          </div>
        </div>
      </aside>
      <div className="flex-1 flex flex-col min-w-0">
        <main className="flex-1 overflow-y-auto">
          {children}
        </main>
      </div>
    </div>
  )
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route path="/app/dashboard" element={<AppLayout><DashboardPage /></AppLayout>} />
        <Route path="/app/subjects" element={<AppLayout><SubjectsPage /></AppLayout>} />
        <Route path="/app/assessment/:sessionId" element={<AssessmentRoomPage />} />
        <Route path="/app/assessment/:sessionId/report" element={<AppLayout><ReportPage /></AppLayout>} />
        <Route path="/app/confidence" element={<AppLayout><ConfidencePage /></AppLayout>} />
        <Route path="/app/knowledge-map/:topicId" element={<AppLayout><KnowledgeMapPage /></AppLayout>} />
        <Route path="/app/challenges" element={<AppLayout><ChallengesPage /></AppLayout>} />
        <Route path="/app/reviews" element={<AppLayout><ReviewsPage /></AppLayout>} />
        <Route path="/app/analytics" element={<AppLayout><AnalyticsPage /></AppLayout>} />
        <Route path="/app/settings" element={<AppLayout><SettingsPage /></AppLayout>} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  )
}
