import { useState } from 'react';
import { Button } from '../ui/button';
import { UserIcon, BotIcon } from './icons';
import { Message } from '../types/chat';
import Markdown from './Markdown';

interface MessageBubbleProps {
  message: Message;
}

export const MessageBubble = ({ message }: MessageBubbleProps) => {
  const isUser = message.role === 'user';
  const isLoading = message.status === 'loading';

  return (
    <div
      className={`flex w-full mb-6 ${isUser ? 'justify-end' : 'justify-start'} group`}
    >
      <div className={`flex max-w-[85%] md:max-w-[75%] gap-3 ${isUser ? 'flex-row-reverse' : 'flex-row'}`}>
        {/* Avatar */}
        <div
          className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 ${
            isUser ? 'bg-indigo-600 text-white' : 'bg-emerald-600 text-white'
          }`}
        >
          {isUser ? <UserIcon /> : <BotIcon />}
        </div>

        {/* Content */}
        <div className={`flex flex-col ${isUser ? 'items-end' : 'items-start'}`}>
          <div className="flex items-center gap-2 mb-1">
            <span className="font-medium text-sm text-slate-700">
              {isUser ? 'You' : 'Research Agent'}
            </span>
            <span className="text-xs text-slate-400">
              {new Date(message.timestamp).toLocaleTimeString([], {
                hour: '2-digit',
                minute: '2-digit',
              })}
            </span>
          </div>

          <div className="bg-white border border-slate-200 rounded-2xl rounded-tl-none px-5 py-3 shadow-sm">
            {isLoading ? (
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                <div className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                <div className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
              </div>
            ) : (
              <Markdown content={message.content} />
            )}
          </div>

          {/* Message actions */}
          {message.status === 'complete' && !isUser && (
            <div className="flex items-center gap-3 mt-2 ml-1 text-xs text-slate-400">
              <button className="hover:text-indigo-600 transition-colors">👍 Good</button>
              <button className="hover:text-indigo-600 transition-colors">👎 Bad</button>
              <button className="hover:text-indigo-600 transition-colors">Copy</button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export const TypingIndicator = () => (
  <div className="flex w-full mb-6 justify-start">
    <div className="flex gap-3 items-start">
      <div className="w-8 h-8 bg-emerald-600 text-white rounded-full flex items-center justify-center flex-shrink-0">
        <BotIcon />
      </div>
      <div className="bg-white border border-slate-200 rounded-2xl rounded-tl-none px-5 py-3 shadow-sm">
        <div className="flex items-center gap-2">
          <div className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
          <div className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
          <div className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
        </div>
      </div>
    </div>
  </div>
);

export const EmptyState = ({ onSampleClick }: { onSampleClick: (text: string) => void }) => (
  <div className="flex-1 flex flex-col items-center justify-center p-8 text-center max-w-2xl mx-auto">
    <div className="w-20 h-20 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-2xl mb-6 flex items-center justify-center shadow-lg">
      <BotIcon />
    </div>
    <h2 className="text-2xl font-bold text-slate-800 mb-3">How can I help you today?</h2>
    <p className="text-slate-500 mb-8">
      I'm your AI research assistant. I can help you with:
    </p>

    <div className="grid grid-cols-1 md:grid-cols-2 gap-3 w-full">
      {[
        'Research latest AI trends',
        'Analyze a PDF document',
        'Write a research report',
        'Execute Python code',
      ].map((sample) => (
        <button
          key={sample}
          onClick={() => onSampleClick(sample)}
          className="p-4 text-left rounded-xl border border-slate-200 bg-white hover:border-indigo-300 hover:bg-indigo-50/50 transition-all duration-200 group"
        >
          <span className="text-sm font-medium text-slate-700 group-hover:text-indigo-700">
            {sample}
          </span>
        </button>
      ))}
    </div>
  </div>
);
