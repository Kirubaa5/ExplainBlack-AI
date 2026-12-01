import { create } from 'zustand'

export type VoiceState =
  | 'IDLE'
  | 'STARTING'
  | 'AI_SPEAKING'
  | 'READY_TO_RECORD'
  | 'RECORDING'
  | 'UPLOADING'
  | 'TRANSCRIBING'
  | 'TRANSCRIPT_REVIEW'
  | 'EVALUATING'
  | 'PREPARING_QUESTION'
  | 'COMPLETED'
  | 'RECOVERABLE_ERROR'

interface VoiceStore {
  state: VoiceState
  mode: 'VOICE' | 'TEXT' | 'HYBRID'
  transcript: string
  audioLevel: number
  timerSeconds: number
  setState: (state: VoiceState) => void
  setMode: (mode: 'VOICE' | 'TEXT' | 'HYBRID') => void
  setTranscript: (transcript: string) => void
  setAudioLevel: (level: number) => void
  setTimerSeconds: (seconds: number) => void
}

export const useVoiceStore = create<VoiceStore>((set) => ({
  state: 'IDLE',
  mode: 'TEXT',
  transcript: '',
  audioLevel: 0,
  timerSeconds: 0,
  setState: (state) => set({ state }),
  setMode: (mode) => set({ mode }),
  setTranscript: (transcript) => set({ transcript }),
  setAudioLevel: (audioLevel) => set({ audioLevel }),
  setTimerSeconds: (timerSeconds) => set({ timerSeconds }),
}))
