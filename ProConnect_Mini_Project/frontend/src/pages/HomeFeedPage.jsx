import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { MessageCircle, Share2, ThumbsUp, Trash2 } from 'lucide-react';
import api from '../api/client';
import { useAuth } from '../context/AuthContext';
import Navbar from '../components/Navbar';

export default function HomeFeedPage() {
  const { user } = useAuth();
  const [posts, setPosts] = useState([]);
  const [suggestedUsers, setSuggestedUsers] = useState([]);
  const [suggestedJobs, setSuggestedJobs] = useState([]);
  const [newPost, setNewPost] = useState('');
  const [commentInputs, setCommentInputs] = useState({});
  const [shareNotice, setShareNotice] = useState('');

  const loadFeedData = async () => {
    const [postsRes, usersRes, jobsRes] = await Promise.all([
      api.get('/posts'),
      api.get('/network/users'),
      api.get('/jobs'),
    ]);
    setPosts(postsRes.data.posts || []);
    setSuggestedUsers((usersRes.data.users || []).slice(0, 3));
    setSuggestedJobs((jobsRes.data.jobs || []).slice(0, 3));
  };

  useEffect(() => {
    loadFeedData();
  }, []);

  const handleCreatePost = async (e) => {
    e.preventDefault();
    if (!newPost.trim()) return;
    const res = await api.post('/posts', { content: newPost });
    setPosts([res.data.post, ...posts]);
    setNewPost('');
  };

  const handleLike = async (postId) => {
    const res = await api.post(`/posts/${postId}/like`);
    setPosts(posts.map((p) => (p.id === postId ? res.data.post : p)));
  };

  const handleComment = async (e, postId) => {
    e.preventDefault();
    const text = (commentInputs[postId] || '').trim();
    if (!text) return;
    const res = await api.post(`/posts/${postId}/comment`, { content: text });
    setPosts(posts.map((p) => (p.id === postId ? res.data.post : p)));
    setCommentInputs({ ...commentInputs, [postId]: '' });
  };

  const handleDelete = async (postId) => {
    await api.delete(`/posts/${postId}`);
    setPosts(posts.filter((p) => p.id !== postId));
  };

  return (
    <div className="min-h-screen bg-slate-100" data-testid="home-feed-page">
      <Navbar />
      <div className="max-w-7xl mx-auto px-4 py-6 grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Sidebar */}
        <aside className="lg:col-span-3 space-y-4">
          <div className="bg-white rounded-xl border border-slate-200 overflow-hidden shadow-sm">
            <div className="h-16 bg-gradient-to-r from-brand-600 to-indigo-600" />
            <div className="p-4 -mt-8 text-center">
              <div className="w-16 h-16 mx-auto rounded-full bg-white border-4 border-white shadow flex items-center justify-center bg-brand-100 text-brand-700 font-bold text-xl">
                {user?.full_name?.[0] || 'P'}
              </div>
              <Link
                to={`/profile/${user?.id}`}
                data-testid="sidebar-profile-link"
                className="block mt-2 font-bold text-slate-900 hover:underline"
              >
                {user?.full_name}
              </Link>
              <p className="text-xs text-slate-600 mt-1">{user?.headline}</p>
              <p className="text-xs text-slate-500 mt-0.5">{user?.location}</p>
            </div>
          </div>
        </aside>

        {/* Center Feed */}
        <main className="lg:col-span-6 space-y-4">
          <form
            onSubmit={handleCreatePost}
            className="bg-white rounded-xl border border-slate-200 p-4 shadow-sm"
            data-testid="create-post-form"
          >
            <textarea
              rows={3}
              data-testid="create-post-input"
              value={newPost}
              onChange={(e) => setNewPost(e.target.value)}
              placeholder="Start a post, share an update or milestone..."
              className="w-full p-3 rounded-lg border border-slate-200 focus:ring-2 focus:ring-brand-500 focus:outline-none text-sm"
            />
            <div className="mt-3 flex justify-end">
              <button
                type="submit"
                data-testid="create-post-submit"
                className="px-5 py-2 rounded-lg bg-brand-600 hover:bg-brand-700 text-white text-sm font-semibold transition"
              >
                Post
              </button>
            </div>
          </form>

          {shareNotice && (
            <div className="p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-700 text-sm">
              {shareNotice}
            </div>
          )}

          {posts.map((post) => (
            <article
              key={post.id}
              data-testid={`post-card-${post.id}`}
              className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm"
            >
              <div className="flex items-start justify-between">
                <div>
                  <Link
                    to={`/profile/${post.user_id}`}
                    className="font-bold text-slate-900 hover:underline"
                  >
                    {post.author_name}
                  </Link>
                  <p className="text-xs text-slate-500">{post.author_headline}</p>
                </div>
                {(post.user_id === user?.id || user?.role === 'admin') && (
                  <button
                    onClick={() => handleDelete(post.id)}
                    data-testid={`delete-post-${post.id}`}
                    className="text-slate-400 hover:text-rose-600 p-1 rounded"
                    title="Delete post"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                )}
              </div>

              <p className="mt-3 text-slate-800 text-sm whitespace-pre-line" data-testid={`post-content-${post.id}`}>
                {post.content}
              </p>

              <div className="mt-4 pt-3 border-t border-slate-100 flex items-center gap-4 text-xs text-slate-600">
                <button
                  onClick={() => handleLike(post.id)}
                  data-testid={`like-post-${post.id}`}
                  className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg transition ${
                    post.liked_by_me ? 'bg-brand-50 text-brand-600 font-semibold' : 'hover:bg-slate-100'
                  }`}
                >
                  <ThumbsUp className="w-4 h-4" />
                  <span>Like ({post.likes_count})</span>
                </button>
                <span className="inline-flex items-center gap-1.5">
                  <MessageCircle className="w-4 h-4" />
                  <span>{post.comments_count} Comments</span>
                </span>
                <button
                  onClick={() => setShareNotice(`Post #${post.id} link copied to clipboard!`)}
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg hover:bg-slate-100"
                >
                  <Share2 className="w-4 h-4" />
                  <span>Share</span>
                </button>
              </div>

              {/* Comments */}
              <div className="mt-3 space-y-2">
                {post.comments?.map((c) => (
                  <div key={c.id} className="bg-slate-50 rounded-lg px-3 py-2 text-xs">
                    <span className="font-semibold text-slate-900">{c.author_name}: </span>
                    <span className="text-slate-700">{c.content}</span>
                  </div>
                ))}
                <form onSubmit={(e) => handleComment(e, post.id)} className="flex gap-2 mt-2">
                  <input
                    type="text"
                    data-testid={`comment-input-${post.id}`}
                    value={commentInputs[post.id] || ''}
                    onChange={(e) => setCommentInputs({ ...commentInputs, [post.id]: e.target.value })}
                    placeholder="Add a comment..."
                    className="flex-1 px-3 py-1.5 rounded-lg border border-slate-200 text-xs focus:ring-2 focus:ring-brand-500 focus:outline-none"
                  />
                  <button
                    type="submit"
                    data-testid={`comment-submit-${post.id}`}
                    className="px-3 py-1.5 rounded-lg bg-slate-800 text-white text-xs font-semibold hover:bg-slate-900"
                  >
                    Comment
                  </button>
                </form>
              </div>
            </article>
          ))}
        </main>

        {/* Right Sidebar */}
        <aside className="lg:col-span-3 space-y-4">
          <div className="bg-white rounded-xl border border-slate-200 p-4 shadow-sm">
            <h2 className="font-bold text-sm text-slate-900 mb-3">Suggested Connections</h2>
            <div className="space-y-3">
              {suggestedUsers.map((u) => (
                <div key={u.id} className="flex items-center justify-between gap-2 text-xs">
                  <div>
                    <Link to={`/profile/${u.id}`} className="font-semibold text-slate-900 hover:underline">
                      {u.full_name}
                    </Link>
                    <p className="text-slate-500 line-clamp-1">{u.headline}</p>
                  </div>
                  <Link
                    to="/network"
                    className="px-2.5 py-1 rounded-md border border-brand-600 text-brand-600 font-semibold hover:bg-brand-50"
                  >
                    View
                  </Link>
                </div>
              ))}
            </div>
          </div>

          <div className="bg-white rounded-xl border border-slate-200 p-4 shadow-sm">
            <h2 className="font-bold text-sm text-slate-900 mb-3">Recommended Jobs</h2>
            <div className="space-y-3">
              {suggestedJobs.map((j) => (
                <div key={j.id} className="text-xs border-b border-slate-100 pb-2 last:border-none">
                  <Link to="/jobs" className="font-semibold text-slate-900 hover:underline">
                    {j.title}
                  </Link>
                  <p className="text-slate-600">{j.company}</p>
                  <p className="text-slate-400">{j.location}</p>
                </div>
              ))}
            </div>
          </div>
        </aside>
      </div>
    </div>
  );
}
