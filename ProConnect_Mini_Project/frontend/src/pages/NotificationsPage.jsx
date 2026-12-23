import React, { useEffect, useState } from 'react';
import { Bell, Briefcase, Heart, MessageCircle, Users } from 'lucide-react';
import api from '../api/client';
import Navbar from '../components/Navbar';

export default function NotificationsPage() {
  const [items, setItems] = useState([]);

  const loadNotifications = async () => {
    const res = await api.get('/notifications');
    setItems(res.data.notifications || []);
  };

  useEffect(() => {
    loadNotifications();
  }, []);

  const iconFor = (cat) => {
    switch (cat) {
      case 'connection':
        return <Users className="w-5 h-5 text-brand-600" />;
      case 'like':
        return <Heart className="w-5 h-5 text-rose-500" />;
      case 'comment':
        return <MessageCircle className="w-5 h-5 text-indigo-600" />;
      case 'job':
        return <Briefcase className="w-5 h-5 text-emerald-600" />;
      default:
        return <Bell className="w-5 h-5 text-slate-500" />;
    }
  };

  return (
    <div className="min-h-screen bg-slate-100" data-testid="notifications-page">
      <Navbar />
      <div className="max-w-3xl mx-auto px-4 py-6">
        <div className="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
          <div className="p-5 border-b border-slate-200">
            <h1 className="text-xl font-bold text-slate-900">Notifications</h1>
          </div>
          <div className="divide-y divide-slate-100" data-testid="notifications-list">
            {items.length === 0 ? (
              <div className="p-6 text-sm text-slate-500">You have no notifications yet.</div>
            ) : (
              items.map((n) => (
                <div key={n.id} className="p-4 flex items-start gap-3 hover:bg-slate-50" data-testid={`notification-item-${n.id}`}>
                  <div className="p-2 rounded-lg bg-slate-100">{iconFor(n.category)}</div>
                  <div className="flex-1">
                    <p className="text-sm text-slate-800 font-medium">{n.message}</p>
                    <span className="text-xs text-slate-400">
                      {n.created_at ? new Date(n.created_at).toLocaleString() : ''}
                    </span>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
