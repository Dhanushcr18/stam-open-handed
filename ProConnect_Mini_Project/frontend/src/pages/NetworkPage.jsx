import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Check, Search, UserMinus, UserPlus, X } from 'lucide-react';
import api from '../api/client';
import Navbar from '../components/Navbar';

export default function NetworkPage() {
  const [users, setUsers] = useState([]);
  const [query, setQuery] = useState('');

  const loadUsers = async (search = '') => {
    const res = await api.get('/network/users', { params: search ? { q: search } : {} });
    setUsers(res.data.users || []);
  };

  useEffect(() => {
    loadUsers();
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    loadUsers(query);
  };

  const handleConnect = async (receiverId) => {
    await api.post('/network/request', { receiver_id: receiverId });
    loadUsers(query);
  };

  const handleRespond = async (connectionId, action) => {
    await api.post('/network/respond', { connection_id: connectionId, action });
    loadUsers(query);
  };

  const handleRemove = async (connectionId) => {
    await api.delete(`/network/remove/${connectionId}`);
    loadUsers(query);
  };

  return (
    <div className="min-h-screen bg-slate-100" data-testid="network-page">
      <Navbar />
      <div className="max-w-5xl mx-auto px-4 py-6 space-y-6">
        <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <h1 className="text-xl font-bold text-slate-900">My Network</h1>
            <p className="text-sm text-slate-600">Discover professionals and manage connections.</p>
          </div>
          <form onSubmit={handleSearch} className="flex gap-2">
            <input
              type="text"
              data-testid="network-search-input"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search people by name..."
              className="px-3.5 py-2 rounded-lg border border-slate-300 text-sm w-64 focus:ring-2 focus:ring-brand-500 focus:outline-none"
            />
            <button
              type="submit"
              data-testid="network-search-btn"
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-brand-600 text-white text-sm font-semibold hover:bg-brand-700"
            >
              <Search className="w-4 h-4" />
              Search
            </button>
          </form>
        </div>

        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4" data-testid="network-users-grid">
          {users.map((u) => {
            const conn = u.connection;
            return (
              <div
                key={u.id}
                data-testid={`network-user-card-${u.id}`}
                className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm flex flex-col justify-between"
              >
                <div>
                  <div className="w-12 h-12 rounded-full bg-brand-100 text-brand-700 font-bold flex items-center justify-center text-lg mb-3">
                    {u.full_name?.[0]}
                  </div>
                  <Link
                    to={`/profile/${u.id}`}
                    data-testid={`network-user-name-${u.id}`}
                    className="font-bold text-slate-900 hover:underline"
                  >
                    {u.full_name}
                  </Link>
                  <p className="text-xs text-slate-600 mt-1">{u.headline}</p>
                  <p className="text-xs text-slate-400 mt-0.5">{u.location}</p>
                </div>

                <div className="mt-4 pt-3 border-t border-slate-100">
                  {!conn || conn.status === 'rejected' ? (
                    <button
                      onClick={() => handleConnect(u.id)}
                      data-testid={`connect-btn-${u.id}`}
                      className="w-full inline-flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg border border-brand-600 text-brand-600 text-xs font-semibold hover:bg-brand-50"
                    >
                      <UserPlus className="w-4 h-4" />
                      Connect
                    </button>
                  ) : conn.status === 'pending' && conn.direction === 'outgoing' ? (
                    <span
                      data-testid={`connection-status-${u.id}`}
                      className="block text-center py-2 rounded-lg bg-amber-50 text-amber-700 text-xs font-semibold"
                    >
                      Pending Request
                    </span>
                  ) : conn.status === 'pending' && conn.direction === 'incoming' ? (
                    <div className="flex gap-2">
                      <button
                        onClick={() => handleRespond(conn.connection_id, 'accept')}
                        data-testid={`accept-btn-${u.id}`}
                        className="flex-1 inline-flex items-center justify-center gap-1 px-2 py-2 rounded-lg bg-brand-600 text-white text-xs font-semibold hover:bg-brand-700"
                      >
                        <Check className="w-3.5 h-3.5" />
                        Accept
                      </button>
                      <button
                        onClick={() => handleRespond(conn.connection_id, 'reject')}
                        data-testid={`reject-btn-${u.id}`}
                        className="flex-1 inline-flex items-center justify-center gap-1 px-2 py-2 rounded-lg border border-slate-300 text-slate-700 text-xs font-semibold hover:bg-slate-50"
                      >
                        <X className="w-3.5 h-3.5" />
                        Ignore
                      </button>
                    </div>
                  ) : (
                    <div className="flex items-center justify-between gap-2">
                      <span
                        data-testid={`connection-status-${u.id}`}
                        className="text-xs font-semibold text-emerald-700 bg-emerald-50 px-2.5 py-1.5 rounded-lg"
                      >
                        Connected
                      </span>
                      <button
                        onClick={() => handleRemove(conn.connection_id)}
                        data-testid={`remove-conn-btn-${u.id}`}
                        className="inline-flex items-center gap-1 text-xs text-rose-600 hover:underline"
                      >
                        <UserMinus className="w-3.5 h-3.5" />
                        Remove
                      </button>
                    </div>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
