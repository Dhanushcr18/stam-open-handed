import React, { useEffect, useState } from 'react';
import { Briefcase, FileText, Trash2, Users } from 'lucide-react';
import api from '../api/client';
import Navbar from '../components/Navbar';

export default function AdminDashboardPage() {
  const [stats, setStats] = useState(null);
  const [error, setError] = useState('');

  const loadStats = async () => {
    try {
      const res = await api.get('/admin/stats');
      setStats(res.data);
    } catch (err) {
      setError(err.response?.data?.error || 'Admin access required.');
    }
  };

  useEffect(() => {
    loadStats();
  }, []);

  const handleDeleteJob = async (id) => {
    await api.delete(`/admin/jobs/${id}`);
    loadStats();
  };

  const handleDeletePost = async (id) => {
    await api.delete(`/posts/${id}`);
    loadStats();
  };

  return (
    <div className="min-h-screen bg-slate-100" data-testid="admin-page">
      <Navbar />
      <div className="max-w-6xl mx-auto px-4 py-6 space-y-6">
        <h1 className="text-2xl font-bold text-slate-900">Admin Dashboard</h1>

        {error && (
          <div className="p-4 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-sm">
            {error}
          </div>
        )}

        {stats && (
          <>
            <div className="grid sm:grid-cols-3 gap-4">
              <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm flex items-center gap-4">
                <div className="p-3 rounded-xl bg-brand-50 text-brand-600"><Users className="w-6 h-6" /></div>
                <div>
                  <div className="text-xs text-slate-500 uppercase font-semibold">Total Users</div>
                  <div className="text-2xl font-bold text-slate-900" data-testid="admin-total-users">{stats.total_users}</div>
                </div>
              </div>
              <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm flex items-center gap-4">
                <div className="p-3 rounded-xl bg-indigo-50 text-indigo-600"><FileText className="w-6 h-6" /></div>
                <div>
                  <div className="text-xs text-slate-500 uppercase font-semibold">Total Posts</div>
                  <div className="text-2xl font-bold text-slate-900" data-testid="admin-total-posts">{stats.total_posts}</div>
                </div>
              </div>
              <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm flex items-center gap-4">
                <div className="p-3 rounded-xl bg-emerald-50 text-emerald-600"><Briefcase className="w-6 h-6" /></div>
                <div>
                  <div className="text-xs text-slate-500 uppercase font-semibold">Total Jobs</div>
                  <div className="text-2xl font-bold text-slate-900" data-testid="admin-total-jobs">{stats.total_jobs}</div>
                </div>
              </div>
            </div>

            <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm" data-testid="admin-users-table">
              <h2 className="font-bold text-slate-900 mb-3">Registered Users</h2>
              <div className="overflow-x-auto">
                <table className="w-full text-sm text-left">
                  <thead className="text-xs uppercase text-slate-500 border-b">
                    <tr><th className="py-2">ID</th><th>Name</th><th>Email</th><th>Role</th></tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {stats.users.map((u) => (
                      <tr key={u.id}>
                        <td className="py-2">{u.id}</td>
                        <td className="font-medium">{u.full_name}</td>
                        <td>{u.email}</td>
                        <td><span className="px-2 py-0.5 rounded bg-slate-100 text-xs">{u.role}</span></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="grid md:grid-cols-2 gap-5">
              <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm" data-testid="admin-jobs-table">
                <h2 className="font-bold text-slate-900 mb-3">Job Listings</h2>
                <div className="space-y-2">
                  {stats.jobs.map((j) => (
                    <div key={j.id} className="flex items-center justify-between text-sm p-2.5 rounded-lg bg-slate-50">
                      <div>
                        <div className="font-semibold text-slate-900">{j.title}</div>
                        <div className="text-xs text-slate-500">{j.company} &bull; {j.location}</div>
                      </div>
                      <button onClick={() => handleDeleteJob(j.id)} className="text-rose-600 hover:bg-rose-50 p-1.5 rounded">
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  ))}
                </div>
              </div>

              <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm" data-testid="admin-posts-table">
                <h2 className="font-bold text-slate-900 mb-3">Recent Posts</h2>
                <div className="space-y-2">
                  {stats.posts.map((p) => (
                    <div key={p.id} className="flex items-center justify-between text-sm p-2.5 rounded-lg bg-slate-50 gap-2">
                      <div className="line-clamp-2 text-xs text-slate-700">
                        <span className="font-semibold">{p.author_name}: </span>{p.content}
                      </div>
                      <button onClick={() => handleDeletePost(p.id)} className="text-rose-600 hover:bg-rose-50 p-1.5 rounded">
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
}
