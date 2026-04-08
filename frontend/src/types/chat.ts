export interface Message {
  id: string;
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp: number;
  status?: 'sending' | 'sent' | 'loading' | 'complete';
  error?: string;
}

export interface ChatSession {
  id: string;
  title: string;
  messages: Message[];
  createdAt: number;
  updatedAt: number;
}

export interface ChatState {
  currentSessionId: string;
  sessions: ChatSession[];
  messages: Message[];
  isTyping: boolean;
  selectedModel: string;
}

export interface ApiError {
  message: string;
  status?: number;
}
