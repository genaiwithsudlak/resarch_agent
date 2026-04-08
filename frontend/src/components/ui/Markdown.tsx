import React from 'react';
import ReactMarkdown from 'react-markdown';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { atomDark } from 'react-syntax-highlighter/dist/esm/styles/prism';
import { CheckIcon, RefreshIcon } from '../icons';

interface MarkdownProps {
  content: string;
  className?: string;
}

const CodeBlock = ({ language, value }: { language: string; value: string }) => {
  const [copied, setCopied] = React.useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(value);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="my-4 rounded-lg overflow-hidden bg-slate-900 border border-slate-700">
      <div className="flex items-center justify-between px-4 py-2 bg-slate-800 border-b border-slate-700">
        <span className="text-xs font-medium text-slate-300 uppercase">{language || 'code'}</span>
        <button
          onClick={handleCopy}
          className="flex items-center gap-1.5 text-xs text-slate-400 hover:text-white transition-colors"
        >
          {copied ? <CheckIcon /> : <RefreshIcon />}
          {copied ? 'Copied!' : 'Copy'}
        </button>
      </div>
      <div className="p-4 overflow-x-auto">
        <SyntaxHighlighter language={language || 'text'} style={atomDark}>
          {value}
        </SyntaxHighlighter>
      </div>
    </div>
  );
};

const Markdown = ({ content, className }: MarkdownProps) => {
  return (
    <div className={`prose prose-slate max-w-none ${className || ''}`}>
      <ReactMarkdown
        components={{
          code: ({ className: codeClassName, children, ...props }: any) => {
            const match = /language-(\w+)/.exec(codeClassName || '');
            return match ? (
              <CodeBlock language={match[1]} value={String(children)} />
            ) : (
              <code className="bg-slate-100 px-2 py-1 rounded text-sm" {...props}>
                {children}
              </code>
            );
          },
          p: ({ children }) => <p className="mb-3 last:mb-0">{children}</p>,
          h1: ({ children }) => <h1 className="text-2xl font-bold mt-4 mb-2">{children}</h1>,
          h2: ({ children }) => <h2 className="text-xl font-semibold mt-3 mb-2">{children}</h2>,
          h3: ({ children }) => <h3 className="text-lg font-medium mt-2 mb-2">{children}</h3>,
          ul: ({ children }) => <ul className="list-disc ml-6 space-y-1">{children}</ul>,
          ol: ({ children }) => <ol className="list-decimal ml-6 space-y-1">{children}</ol>,
          li: ({ children }) => <li className="ml-2">{children}</li>,
          a: ({ children, href }) => (
            <a href={href} target="_blank" rel="noopener noreferrer" className="text-indigo-600 underline hover:text-indigo-700">
              {children}
            </a>
          ),
          blockquote: ({ children }) => (
            <blockquote className="border-l-4 border-indigo-500 pl-4 italic text-slate-600 my-3">
              {children}
            </blockquote>
          ),
          table: ({ children }) => <table className="min-w-full divide-y divide-slate-200">{children}</table>,
          thead: ({ children }) => <thead className="bg-slate-50">{children}</thead>,
          tbody: ({ children }) => <tbody className="bg-white divide-y divide-slate-200">{children}</tbody>,
          tr: ({ children }) => <tr>{children}</tr>,
          th: ({ children }) => (
            <th className="px-3 py-2 text-left text-xs font-medium text-slate-500 uppercase tracking-wider">{children}</th>
          ),
          td: ({ children }) => (
            <td className="px-3 py-2 whitespace-nowrap text-sm text-slate-700">{children}</td>
          ),
        }}
      >
        {content}
      </ReactMarkdown>
    </div>
  );
};

export default Markdown;
