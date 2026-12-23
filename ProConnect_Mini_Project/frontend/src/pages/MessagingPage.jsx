import React, { useEffect, useState } from 'react';
import { Send } from 'lucide-react';
import api from '../api/client';
import { useAuth } from '../context/AuthContext';
import Navbar from '../components/Navbar';

export default function MessagingPage() {
  const { user } = useAuth();
  const [peers, setPeers] = useState([]);
  const [activePeer, setActivePeer] = useState(null);
  const [messages, setMessages] = useState([]);
  const [text, setText] = useState('');

  useEffect(() => {
    api.get('/messages/conversations').then((res) => {
      const list = res.data.users || [];
      setPeers(list);
      if (list.length > 0) setActivePeer(list[0]);
    });
  }, []);

  useEffect(() => {
    if (!activePeer) return;
    api.get(`/messages/${activePeer.id}`).then((res) => {
      setMessages(res.data.messages || []);
    });
  }, [activePeer]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!text.trim() || !activePeer) return;
    const res = await api.post('/messages', { receiver_id: activePeer.id, content: text.trim() });
    setMessages([...messages, res.data.message]);
    setText('');
  };

  return (
    <div className="min-h-screen bg-slate-100" data-testid="messaging-page">
      <Navbar />
      <div className="max-w-5xl mx-auto px-4 py-6">
        <div className="bg-white rounded-xl border border-slate-200 shadow-sm grid md:grid-cols-12 overflow-hidden min-h-[540px]">
          <aside className="md:col-span-4 border-r border-slate-200 bg-slate-50">
            <div className="p-4 border-b border-slate-200 font-bold text-slate-900">Messaging</div>
            <div className="divide-y divide-slate-200">
              {peers.map((p) => (
                <button
                  key={p.id}
                  onClick={() => setActivePeer(p)}
                  data-testid={`conversation-peer-${p.id}`}
                  className={`w-full text-left p-4 hover:bg-white transition ${
                    activePeer?.id === p.id ? 'bg-white border-l-4 border-brand-600' : ''
                  }`}
                >
                  <div className="font-semibold text-sm text-slate-900">{p.full_name}</div>
                  <div className="text-xs text-slate-500 line-clamp-1">{p.headline}</div>
                </button>
              ))}
            </div>
          </aside>

          <section className="md:col-span-8 flex flex-col">
            <div className="p-4 border-b border-slate-200 font-bold text-slate-900">
              {activePeer ? activePeer.full_name : 'Select a conversation'}
            </div>

            <div className="flex-1 p-4 space-y-3 overflow-y-auto max-h-[420px]" data-testid="messages-list">
              {messages.map((m) => {
                const mine = m.sender_id === user?.id;
                return (
                  <div key={m.id} className={`flex ${mine ? 'justify-end' : 'justify-start'}`}>
                    <div
                      className={`max-w-xs sm:max-w-md px-4 py-2.5 rounded-2xl text-sm ${
                        mine ? 'bg-brand-600 text-white' : 'bg-slate-100 text-slate-900'
                      }`}
                    >
                      <p>{m.content}</p>
                      <span className={`block text-[10px] mt-1 ${mine ? 'text-brand-100' : 'text-slate-400'}`}>
                        {m.created_at ? new Date(m.created_at).toLocaleTimeString() : ''}
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>

            <form onSubmit={handleSend} className="p-4 border-t border-slate-200 flex gap-2">
              <input
                type="text"
                data-testid="message-input"
                value={text}
                onChange={(e) => setText(e.target.value)}
                placeholder="Write a message..."
                className="flex-1 px-4 py-2 rounded-lg border border-slate-300 text-sm focus:ring-2 focus:ring-brand-500 focus:outline-none"
              />
              <button
                type="submit"
                data-testid="message-send-btn"
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-brand-600 text-white text-sm font-semibold hover:bg-brand-700"
              >
                <Send className="w-4 h-4" />
                Send
              </button>
            </form>
          </section>
        </div>
      </div>
    </div>
  );
}
