import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { Briefcase, GraduationCap, MapPin, Pencil, Plus } from 'lucide-react';
import api from '../api/client';
import { useAuth } from '../context/AuthContext';
import Navbar from '../components/Navbar';

export default function ProfilePage() {
  const { userId } = useParams();
  const { user, refreshUser } = useAuth();
  const targetId = Number(userId || user?.id);
  const isOwner = user?.id === targetId;

  const [data, setData] = useState(null);
  const [editing, setEditing] = useState(false);
  const [editForm, setEditForm] = useState({ full_name: '', headline: '', location: '', about: '' });
  const [newSkill, setNewSkill] = useState('');
  const [statusMsg, setStatusMsg] = useState('');

  const loadProfile = async () => {
    const res = await api.get(`/profiles/${targetId}`);
    setData(res.data);
    setEditForm({
      full_name: res.data.user.full_name || '',
      headline: res.data.profile.headline || '',
      location: res.data.profile.location || '',
      about: res.data.profile.about || '',
    });
  };

  useEffect(() => {
    loadProfile();
  }, [targetId]);

  const handleSaveProfile = async (e) => {
    e.preventDefault();
    const res = await api.put(`/profiles/${targetId}`, editForm);
    setData(res.data);
    if (isOwner) refreshUser(res.data.user);
    setEditing(false);
    setStatusMsg('Profile updated successfully.');
  };

  const handleAddSkill = async (e) => {
    e.preventDefault();
    if (!newSkill.trim()) return;
    await api.post('/profiles/skills', { name: newSkill.trim() });
    setNewSkill('');
    loadProfile();
  };

  if (!data) {
    return (
      <div className="min-h-screen bg-slate-100">
        <Navbar />
        <div className="max-w-4xl mx-auto p-8 text-slate-600">Loading profile...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-100" data-testid="profile-page">
      <Navbar />
      <div className="max-w-4xl mx-auto px-4 py-6 space-y-5">
        {statusMsg && (
          <div data-testid="profile-status-msg" className="p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-700 text-sm">
            {statusMsg}
          </div>
        )}

        {/* Header Card */}
        <section className="bg-white rounded-xl border border-slate-200 overflow-hidden shadow-sm">
          <div className="h-32 bg-gradient-to-r from-brand-700 via-brand-600 to-indigo-600" />
          <div className="px-6 pb-6 -mt-12">
            <div className="flex items-end justify-between">
              <div className="w-24 h-24 rounded-full bg-brand-100 border-4 border-white shadow flex items-center justify-center text-brand-700 text-3xl font-bold">
                {data.user.full_name?.[0]}
              </div>
              {isOwner && (
                <button
                  onClick={() => setEditing(!editing)}
                  data-testid="edit-profile-btn"
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg border border-slate-300 text-sm font-semibold text-slate-700 hover:bg-slate-50"
                >
                  <Pencil className="w-4 h-4" />
                  Edit Profile
                </button>
              )}
            </div>

            <h1 className="mt-3 text-2xl font-bold text-slate-900" data-testid="profile-fullname">
              {data.user.full_name}
            </h1>
            <p className="text-slate-700 font-medium" data-testid="profile-headline">
              {data.profile.headline}
            </p>
            <p className="mt-1 inline-flex items-center gap-1 text-sm text-slate-500" data-testid="profile-location">
              <MapPin className="w-4 h-4" />
              {data.profile.location}
            </p>

            {editing && (
              <form onSubmit={handleSaveProfile} className="mt-5 p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-600 mb-1">Full Name</label>
                  <input
                    type="text"
                    data-testid="edit-fullname-input"
                    value={editForm.full_name}
                    onChange={(e) => setEditForm({ ...editForm, full_name: e.target.value })}
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-600 mb-1">Headline</label>
                  <input
                    type="text"
                    data-testid="edit-headline-input"
                    value={editForm.headline}
                    onChange={(e) => setEditForm({ ...editForm, headline: e.target.value })}
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-600 mb-1">Location</label>
                  <input
                    type="text"
                    data-testid="edit-location-input"
                    value={editForm.location}
                    onChange={(e) => setEditForm({ ...editForm, location: e.target.value })}
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-600 mb-1">About</label>
                  <textarea
                    rows={3}
                    data-testid="edit-about-input"
                    value={editForm.about}
                    onChange={(e) => setEditForm({ ...editForm, about: e.target.value })}
                    className="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm"
                  />
                </div>
                <div className="flex gap-2">
                  <button
                    type="submit"
                    data-testid="save-profile-btn"
                    className="px-4 py-2 rounded-lg bg-brand-600 text-white text-sm font-semibold hover:bg-brand-700"
                  >
                    Save Changes
                  </button>
                  <button
                    type="button"
                    onClick={() => setEditing(false)}
                    className="px-4 py-2 rounded-lg border border-slate-300 text-sm"
                  >
                    Cancel
                  </button>
                </div>
              </form>
            )}
          </div>
        </section>

        {/* About */}
        <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm" data-testid="profile-about-section">
          <h2 className="text-lg font-bold text-slate-900">About</h2>
          <p className="mt-2 text-sm text-slate-700 whitespace-pre-line">
            {data.profile.about || 'No bio added yet.'}
          </p>
        </section>

        {/* Experience */}
        <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm" data-testid="profile-experience-section">
          <h2 className="text-lg font-bold text-slate-900 flex items-center gap-2">
            <Briefcase className="w-5 h-5 text-brand-600" />
            Experience
          </h2>
          <div className="mt-3 space-y-3">
            {data.experience?.length ? (
              data.experience.map((ex) => (
                <div key={ex.id} className="border-l-2 border-brand-200 pl-3">
                  <h3 className="font-semibold text-slate-900 text-sm">{ex.title}</h3>
                  <p className="text-xs text-slate-600">{ex.company} &bull; {ex.duration}</p>
                  <p className="text-xs text-slate-500 mt-1">{ex.description}</p>
                </div>
              ))
            ) : (
              <p className="text-sm text-slate-500">No experience listed.</p>
            )}
          </div>
        </section>

        {/* Education */}
        <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm" data-testid="profile-education-section">
          <h2 className="text-lg font-bold text-slate-900 flex items-center gap-2">
            <GraduationCap className="w-5 h-5 text-brand-600" />
            Education
          </h2>
          <div className="mt-3 space-y-3">
            {data.education?.length ? (
              data.education.map((ed) => (
                <div key={ed.id}>
                  <h3 className="font-semibold text-slate-900 text-sm">{ed.institution}</h3>
                  <p className="text-xs text-slate-600">{ed.degree} in {ed.field_of_study} ({ed.start_year} - {ed.end_year})</p>
                </div>
              ))
            ) : (
              <p className="text-sm text-slate-500">No education listed.</p>
            )}
          </div>
        </section>

        {/* Skills */}
        <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm" data-testid="profile-skills-section">
          <h2 className="text-lg font-bold text-slate-900">Skills</h2>
          <div className="mt-3 flex flex-wrap gap-2" data-testid="skills-list">
            {data.skills?.map((s) => (
              <span
                key={s.id}
                className="px-3 py-1 rounded-full bg-brand-50 text-brand-700 text-xs font-semibold border border-brand-100"
              >
                {s.name}
              </span>
            ))}
          </div>
          {isOwner && (
            <form onSubmit={handleAddSkill} className="mt-4 flex gap-2">
              <input
                type="text"
                data-testid="add-skill-input"
                value={newSkill}
                onChange={(e) => setNewSkill(e.target.value)}
                placeholder="Add a skill (e.g. Pytest)"
                className="flex-1 px-3 py-2 rounded-lg border border-slate-300 text-sm"
              />
              <button
                type="submit"
                data-testid="add-skill-submit"
                className="inline-flex items-center gap-1 px-4 py-2 rounded-lg bg-brand-600 text-white text-sm font-semibold hover:bg-brand-700"
              >
                <Plus className="w-4 h-4" />
                Add Skill
              </button>
            </form>
          )}
        </section>
      </div>
    </div>
  );
}
