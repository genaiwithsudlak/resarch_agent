import { useEffect, useRef, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { MessageBubble, TypingIndicator, EmptyState } from './ChatMessage';
import { SendIcon, MenuIcon, RefreshIcon, TrashIcon } from '../icons';
import { useChatStore } from '../store/useChatStore';
import { sendMessage } from '../api/client';
import Sidebar from './Sidebar';
import Button from './ui/button';
import { useAutoScroll } from '../hooks/useScroll';

export const ChatInterface = () => {
  const navigate = useNavigate();
  const { sessionId } = useParams();
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const [input, setInput] = useState('');
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  const [error, setError] = useState('');

  const messages = useChatStore((state) => state.messages);
  const currentSessionId = useChatStore((state) => state.currentSessionId);
  const isTyping = useChatStore((state) => state.isTyping);
  const addMessage = useChatStore((state) => state.addMessage);
  const updateMessage = useChatStore((state) => state.updateMessage);
  const startTyping = useChatStore((state) => state.startTyping);
  const stopTyping = useChatStore((state) => state.stopTyping);
  const createSession = useChatStore((state) => state.createSession);
  const updateSessionTitle = useChatStore((state) => state.updateSessionTitle);
  const clearMessages = useChatStore((state) => state.clearMessages);

  const scrollToBottom = useAutoScroll(messagesEndRef, true);

  // Auto-scroll when messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages, isTyping, scrollToBottom]);

  // Initialize session
  useEffect(() => {
    if (sessionId && sessionId !== currentSessionId) {
      // Switch to existing session
      // This would be handled by store - simplified for now
    } else if (!sessionId && !messages.length) {
      // Create new session
      const newId = createSession('New Chat');
      navigate(`/chat/${newId}`);
    }
  }, [sessionId, currentSessionId, messages.length, createSession, navigate]);

  const handleSendMessage = async (e?: React.FormEvent) => {
    e?.preventDefault();
    if (!input.trim()) return;

    const userMessage = {
      id: crypto.randomUUID(),
      role: 'user' as const,
      content: input.trim(),
      timestamp: Date.now(),
      status: 'complete' as const,
    };

    addMessage(userMessage);
    setInput('');

    // Create placeholder for assistant response
    const assistantMessageId = crypto.randomUUID();
    const assistantMessage = {
      id: assistantMessageId,
      role: 'assistant' as const,
      content: '',
      timestamp: Date.now(),
      status: 'loading' as const,
    };
    addMessage(assistantMessage);

    startTyping();

    try {
      // Update session title if this is the first user message
      if (messages.length === 0) {
        updateSessionTitle(currentSessionId, input.slice(0, 30));
      }

      // Call API
      const response = await sendMessage(userMessage.content);

      // Update message with response
      updateMessage(assistantMessageId, {
        status: 'complete',
        content: response.result || 'No response received',
      });
    } catch (err) {
      console.error('Error sending message:', err);
      setError(err instanceof Error ? err.message : 'Failed to send message');
      updateMessage(assistantMessageId, {
        status: 'complete',
        content: `Error: ${err instanceof Error ? err.message : 'Unknown error'}`,
      });
    } finally {
      stopTyping();
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const handleClearChat = () => {
    if (window.confirm('Are you sure you want to clear this chat?')) {
      clearMessages();
    }
  };

  const handleSampleClick = (text: string) => {
    setInput(text);
  };

  // Filter messages for current session
  const sessionMessages = messages;

  return (
    <div className="flex h-full overflow-hidden bg-slate-50">
      {/* Sidebar */}
      <Sidebar isOpen={isSidebarOpen} onClose={() => setIsSidebarOpen(false)} />

      {/* Main content */}
      <div className="flex-1 flex flex-col h-full relative">
        {/* Mobile header */}
        <div className="lg:hidden flex items-center justify-between p-4 border-b border-slate-200 bg-white">
          <button
            onClick={() => setIsSidebarOpen(true)}
            className="text-slate-600 hover:text-indigo-600"
          >
            <MenuIcon />
          </button>
          <h1 className="font-semibold text-slate-800">Research Agent</h1>
          <div className="w-8" /> {/* Spacer */}
        </div>

        {/* Desktop header */}
        <div className="hidden lg:flex items-center justify-between px-8 py-4 border-b border-slate-200 bg-white">
          <div className="flex items-center gap-2">
            <button
              onClick={() => setIsSidebarOpen(true)}
              className="p-2 hover:bg-slate-100 rounded-lg transition-colors"
            >
              <MenuIcon />
            </button>
            <h1 className="font-semibold text-lg text-slate-800">Research Agent</h1>
          </div>
          <div className="flex items-center gap-2">
            <Button variant="ghost" size="sm" onClick={handleClearChat} icon={<TrashIcon />}>
              Clear Chat
            </Button>
          </div>
        </div>

        {/* Messages area */}
        <div
          className="flex-1 overflow-y-auto p-4 md:p-8 scroll-smooth"
          ref={messagesEndRef}
        >
          <div className="max-w-3xl mx-auto min-h-[calc(100vh-200px)]">
            {sessionMessages.length === 0 ? (
              <EmptyState onSampleClick={handleSampleClick} />
            ) : (
              <>
                {sessionMessages.map((msg) => (
                  <MessageBubble key={msg.id} message={msg} />
                ))}
                {isTyping && <TypingIndicator />}
              </>
            )}
            <div ref={messagesEndRef} className="h-4" />
          </div>
        </div>

        {/* Error banner */}
        {error && (
          <div className="bg-red-50 border-b border-red-200 px-4 py-2 text-sm text-red-600">
            {error}
            <button
              onClick={() => setError('')}
              className="ml-4 font-medium hover:text-red-800"
            >
              Dismiss
            </button>
          </div>
        )}

        {/* Input area */}
        <div className="p-4 bg-white border-t border-slate-200">
          <div className="max-w-3xl mx-auto">
            <form onSubmit={handleSendMessage} className="relative flex items-end gap-2">
              <div className="flex-1 relative">
                <textarea
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyDown={handleKeyDown}
                  placeholder="Ask me anything..."
                  className="w-full border border-slate-300 rounded-xl px-4 py-3 pr-12 resize-none focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent shadow-sm min-h-[56px] max-h-48 overflow-y-auto"
                  rows={1}
                  style={{ minHeight: '56px', height: `${Math.min(input.split('\n').length * 24 + 56, 128)}px` }}
                />
                <div className="absolute bottom-3 right-3 text-slate-400">
                  <span className="text-xs">Shift+Enter for new line</span>
                </div>
              </div>

              <Button
                type="submit"
                variant="primary"
                size="lg"
                disabled={!input.trim() || isTyping}
                icon={<SendIcon />}
              >
                Send
              </Button>
            </form>
            <div className="mt-2 text-center">
              <p className="text-xs text-slate-400">
                Research Agent can make mistakes. Consider checking important information.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChatInterface;
