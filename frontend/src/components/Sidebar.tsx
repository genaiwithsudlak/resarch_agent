import { useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { PlusIcon, TrashIcon, MenuIcon, XIcon } from './icons';
import { useChatStore } from '../store/useChatStore';
import Button from './ui/button';
import { Card, CardHeader, CardBody } from './ui/card';

interface SidebarProps {
  isOpen: boolean;
  onClose: () => void;
}

export const Sidebar = ({ isOpen, onClose }: SidebarProps) => {
  const navigate = useNavigate();
  const sessions = useChatStore((state) => state.sessions);
  const currentSessionId = useChatStore((state) => state.currentSessionId);
  const deleteSession = useChatStore((state) => state.deleteSession);
  const switchSession = useChatStore((state) => state.switchSession);
  const createSession = useChatStore((state) => state.createSession);

  const handleNewChat = () => {
    const sessionId = createSession('New Research');
    navigate(`/chat/${sessionId}`);
    onClose();
  };

  const handleDeleteSession = (e: React.MouseEvent, sessionId: string) => {
    e.stopPropagation();
    deleteSession(sessionId);
  };

  const handleSelectSession = (sessionId: string) => {
    switchSession(sessionId);
    navigate(`/chat/${sessionId}`);
    onClose();
  };

  return (
    <>
      {/* Mobile overlay */}
      {isOpen && (
        <div
          className="fixed inset-0 bg-black/20 backdrop-blur-sm z-20 lg:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <div
        className={`fixed left-0 top-0 h-full w-72 bg-slate-50 border-r border-slate-200 transform transition-transform duration-300 ease-in-out z-30 flex flex-col ${
          isOpen ? 'translate-x-0' : '-translate-x-full'
        } lg:relative lg:translate-x-0`}
      >
        {/* Header */}
        <div className="p-4">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-lg">RA</span>
              </div>
              <h1 className="font-semibold text-slate-800">Research Agent</h1>
            </div>
            <button onClick={onClose} className="lg:hidden text-slate-500 hover:text-slate-700">
              <XIcon />
            </button>
          </div>

          <Button
            variant="primary"
            className="w-full"
            onClick={handleNewChat}
            icon={<PlusIcon />}
          >
            New Research
          </Button>
        </div>

        {/* Chat History */}
        <div className="flex-1 overflow-y-auto px-2 py-2 space-y-1">
          <div className="px-3 py-2 text-xs font-semibold text-slate-400 uppercase tracking-wider">
            Recent Chats
          </div>

          {sessions.length === 0 ? (
            <div className="px-3 py-8 text-center text-sm text-slate-400">
              No chat history yet. Start a new research!
            </div>
          ) : (
            sessions.map((session) => (
              <div
                key={session.id}
                onClick={() => handleSelectSession(session.id)}
                className={`group relative flex items-center gap-3 px-3 py-2.5 rounded-lg cursor-pointer transition-all duration-200 ${
                  currentSessionId === session.id
                    ? 'bg-indigo-50 border border-indigo-200 text-indigo-700'
                    : 'hover:bg-slate-200 text-slate-700'
                }`}
              >
                <div className="flex-1 min-w-0">
                  <p className="truncate text-sm font-medium">{session.title}</p>
                  <p className="truncate text-xs text-slate-400">
                    {new Date(session.updatedAt).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </p>
                </div>

                <button
                  onClick={(e) => handleDeleteSession(e, session.id)}
                  className="opacity-0 group-hover:opacity-100 p-1 hover:bg-slate-300 rounded transition-all"
                  title="Delete chat"
                >
                  <TrashIcon />
                </button>
              </div>
            ))
          )}
        </div>

        {/* Footer */}
        <div className="p-4 border-t border-slate-200 bg-slate-50">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-full flex items-center justify-center text-white text-xs font-medium">
              ME
            </div>
            <div className="flex-1 min-w-0">
              <p className="text-sm font-medium text-slate-700 truncate">User</p>
              <p className="text-xs text-slate-400 truncate">Free Plan</p>
            </div>
          </div>
        </div>
      </div>
    </>
  );
};

export default Sidebar;
