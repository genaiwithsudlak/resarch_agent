import { create } from 'zustand';

interface ChatStore {
  // State
  messages: Message[];
  isTyping: boolean;
  currentSessionId: string;
  sessions: ChatSession[];
  selectedModel: string;

  // Actions
  addMessage: (message: Message) => void;
  updateMessage: (id: string, updates: Partial<Message>) => void;
  startTyping: () => void;
  stopTyping: () => void;
  createSession: (title?: string) => string;
  switchSession: (sessionId: string) => void;
  deleteSession: (sessionId: string) => void;
  updateSessionTitle: (sessionId: string, title: string) => void;
  setSelectedModel: (model: string) => void;
  clearMessages: () => void;
}

export const useChatStore = create<ChatStore>((set, get) => ({
  messages: [],
  isTyping: false,
  currentSessionId: '',
  sessions: [],
  selectedModel: 'research-agent-v1',

  // Actions
  addMessage: (message) => {
    set((state) => {
      const existingSession = state.sessions.find(
        (s) => s.id === state.currentSessionId
      );

      if (!existingSession) {
        // Create new session if none exists
        const newSession: ChatSession = {
          id: crypto.randomUUID(),
          title: message.content.slice(0, 30) + (message.content.length > 30 ? '...' : ''),
          messages: [message],
          createdAt: Date.now(),
          updatedAt: Date.now(),
        };

        return {
          messages: [message],
          currentSessionId: newSession.id,
          sessions: [newSession, ...state.sessions],
        };
      }

      const updatedMessages = [...existingSession.messages, message];
      const updatedSessions = state.sessions.map((s) =>
        s.id === state.currentSessionId
          ? { ...s, messages: updatedMessages, updatedAt: Date.now() }
          : s
      );

      return { messages: updatedMessages, sessions: updatedSessions };
    });
  },

  updateMessage: (id, updates) => {
    set((state) => ({
      messages: state.messages.map((m) =>
        m.id === id ? { ...m, ...updates } : m
      ),
    }));
  },

  startTyping: () => set({ isTyping: true }),
  stopTyping: () => set({ isTyping: false }),

  createSession: (title = 'New Chat') => {
    const sessionId = crypto.randomUUID();
    const newSession: ChatSession = {
      id: sessionId,
      title,
      messages: [],
      createdAt: Date.now(),
      updatedAt: Date.now(),
    };

    set((state) => ({
      currentSessionId: sessionId,
      sessions: [newSession, ...state.sessions],
      messages: [],
    }));

    return sessionId;
  },

  switchSession: (sessionId) => {
    const session = get().sessions.find((s) => s.id === sessionId);
    if (session) {
      set({ currentSessionId: sessionId, messages: session.messages });
    }
  },

  deleteSession: (sessionId) => {
    set((state) => {
      const newSessions = state.sessions.filter((s) => s.id !== sessionId);
      return {
        sessions: newSessions,
        currentSessionId:
          state.currentSessionId === sessionId && newSessions.length > 0
            ? newSessions[0].id
            : state.currentSessionId,
        messages:
          state.currentSessionId === sessionId ? [] : state.messages,
      };
    });
  },

  updateSessionTitle: (sessionId, title) => {
    set((state) => ({
      sessions: state.sessions.map((s) =>
        s.id === sessionId ? { ...s, title, updatedAt: Date.now() } : s
      ),
    }));
  },

  setSelectedModel: (model) => set({ selectedModel: model }),
  clearMessages: () => set({ messages: [] }),
}));
