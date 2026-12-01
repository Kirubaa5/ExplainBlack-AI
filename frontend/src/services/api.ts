const API_BASE = '/api/v1'

export async function fetchSubjects() {
  const res = await fetch(`${API_BASE}/subjects`)
  if (!res.ok) throw new Error('Failed to fetch subjects')
  return res.json()
}

export async function fetchTopics(subjectId: string) {
  const res = await fetch(`${API_BASE}/subjects/${subjectId}/topics`)
  if (!res.ok) throw new Error('Failed to fetch topics')
  return res.json()
}

export async function fetchTopicDetail(topicId: string) {
  const res = await fetch(`${API_BASE}/topics/${topicId}`)
  if (!res.ok) throw new Error('Failed to fetch topic detail')
  return res.json()
}

export async function createSession(topicId: string, mode: string = 'TEXT') {
  const res = await fetch(`${API_BASE}/sessions`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic_id: topicId, mode }),
  })
  if (!res.ok) throw new Error('Failed to create session')
  return res.json()
}

export async function submitTurn(sessionId: string, responseText: string, modality: string = 'TEXT') {
  const res = await fetch(`${API_BASE}/sessions/${sessionId}/turns`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ response_text: responseText, modality }),
  })
  if (!res.ok) throw new Error('Failed to submit turn')
  return res.json()
}

export async function fetchDashboard() {
  const res = await fetch(`${API_BASE}/dashboard`)
  if (!res.ok) throw new Error('Failed to fetch dashboard')
  return res.json()
}

export async function fetchMasteryAnalytics() {
  const res = await fetch(`${API_BASE}/analytics/mastery`)
  if (!res.ok) throw new Error('Failed to fetch mastery analytics')
  return res.json()
}

export async function fetchConfidenceSummary() {
  const res = await fetch(`${API_BASE}/confidence/summary`)
  if (!res.ok) throw new Error('Failed to fetch confidence summary')
  return res.json()
}

export async function fetchChallenges() {
  const res = await fetch(`${API_BASE}/challenges/recommended`)
  if (!res.ok) throw new Error('Failed to fetch recommended challenges')
  return res.json()
}

export async function fetchReviewsDue() {
  const res = await fetch(`${API_BASE}/reviews/due`)
  if (!res.ok) throw new Error('Failed to fetch due reviews')
  return res.json()
}
