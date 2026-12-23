import React, { useEffect, useState } from 'react';
import { Briefcase, MapPin, Plus, Search } from 'lucide-react';
import api from '../api/client';
import Navbar from '../components/Navbar';

export default function JobsPage() {
  const [jobs, setJobs] = useState([]);
  const [selectedJob, setSelectedJob] = useState(null);
  const [titleQuery, setTitleQuery] = useState('');
  const [locationQuery, setLocationQuery] = useState('');
  const [showPostForm, setShowPostForm] = useState(false);
  const [postForm, setPostForm] = useState({
    title: '',
    company: '',
    location: '',
    job_type: 'Full-time',
    description: '',
  });
  const [feedback, setFeedback] = useState('');
  const [errorMsg, setErrorMsg] = useState('');

  const loadJobs = async (title = titleQuery, location = locationQuery) => {
    const res = await api.get('/jobs', {
      params: {
        ...(title ? { title } : {}),
        ...(location ? { location } : {}),
      },
    });
    const list = res.data.jobs || [];
    setJobs(list);
    if (list.length > 0) {
      setSelectedJob((prev) => list.find((j) => j.id === prev?.id) || list[0]);
    } else {
      setSelectedJob(null);
    }
  };

  useEffect(() => {
    loadJobs('', '');
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    setFeedback('');
    setErrorMsg('');
    loadJobs(titleQuery, locationQuery);
  };

  const handleApply = async (jobId) => {
    setFeedback('');
    setErrorMsg('');
    try {
      const res = await api.post(`/jobs/${jobId}/apply`);
      setFeedback(`Applied for ${res.data.job.title}!`);
      loadJobs(titleQuery, locationQuery);
    } catch (err) {
      setErrorMsg(err.response?.data?.error || 'Could not apply for job.');
    }
  };

  const handleCreateJob = async (e) => {
    e.preventDefault();
    setFeedback('');
    setErrorMsg('');
    try {
      await api.post('/jobs', postForm);
      setShowPostForm(false);
      setPostForm({ title: '', company: '', location: '', job_type: 'Full-time', description: '' });
      setFeedback('Job posted successfully.');
      loadJobs('', '');
    } catch (err) {
      setErrorMsg(err.response?.data?.error || 'Failed to post job.');
    }
  };

  return (
    <div className="min-h-screen bg-slate-100" data-testid="jobs-page">
      <Navbar />
      <div className="max-w-6xl mx-auto px-4 py-6 space-y-5">
        <div className="bg-white rounded-xl border border-slate-200 p-5 shadow-sm">
          <div className="flex flex-wrap items-center justify-between gap-4 mb-4">
            <h1 className="text-xl font-bold text-slate-900">Jobs Board</h1>
            <button
              onClick={() => setShowPostForm(!showPostForm)}
              data-testid="toggle-post-job-btn"
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg border border-brand-600 text-brand-600 text-sm font-semibold hover:bg-brand-50"
            >
              <Plus className="w-4 h-4" />
              Post a Job
            </button>
          </div>

          <form onSubmit={handleSearch} className="grid sm:grid-cols-12 gap-3">
            <input
              type="text"
              data-testid="job-search-title-input"
              value={titleQuery}
              onChange={(e) => setTitleQuery(e.target.value)}
              placeholder="Search by job title (e.g. Python Developer)"
              className="sm:col-span-5 px-3.5 py-2.5 rounded-lg border border-slate-300 text-sm"
            />
            <input
              type="text"
              data-testid="job-search-location-input"
              value={locationQuery}
              onChange={(e) => setLocationQuery(e.target.value)}
              placeholder="Location (e.g. Bengaluru)"
              className="sm:col-span-5 px-3.5 py-2.5 rounded-lg border border-slate-300 text-sm"
            />
            <button
              type="submit"
              data-testid="job-search-submit"
              className="sm:col-span-2 inline-flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-lg bg-brand-600 text-white text-sm font-semibold hover:bg-brand-700"
            >
              <Search className="w-4 h-4" />
              Search
            </button>
          </form>

          {showPostForm && (
            <form onSubmit={handleCreateJob} className="mt-5 p-4 rounded-xl bg-slate-50 border border-slate-200 grid sm:grid-cols-2 gap-3">
              <input
                type="text"
                placeholder="Job Title"
                value={postForm.title}
                onChange={(e) => setPostForm({ ...postForm, title: e.target.value })}
                className="px-3 py-2 rounded-lg border border-slate-300 text-sm"
              />
              <input
                type="text"
                placeholder="Company Name"
                value={postForm.company}
                onChange={(e) => setPostForm({ ...postForm, company: e.target.value })}
                className="px-3 py-2 rounded-lg border border-slate-300 text-sm"
              />
              <input
                type="text"
                placeholder="Location"
                value={postForm.location}
                onChange={(e) => setPostForm({ ...postForm, location: e.target.value })}
                className="px-3 py-2 rounded-lg border border-slate-300 text-sm"
              />
              <select
                value={postForm.job_type}
                onChange={(e) => setPostForm({ ...postForm, job_type: e.target.value })}
                className="px-3 py-2 rounded-lg border border-slate-300 text-sm"
              >
                <option>Full-time</option>
                <option>Hybrid</option>
                <option>Remote</option>
                <option>Internship</option>
              </select>
              <textarea
                rows={3}
                placeholder="Job Description"
                value={postForm.description}
                onChange={(e) => setPostForm({ ...postForm, description: e.target.value })}
                className="sm:col-span-2 px-3 py-2 rounded-lg border border-slate-300 text-sm"
              />
              <button
                type="submit"
                className="sm:col-span-2 py-2 rounded-lg bg-brand-600 text-white text-sm font-semibold hover:bg-brand-700"
              >
                Publish Job
              </button>
            </form>
          )}
        </div>

        {feedback && (
          <div data-testid="job-feedback-msg" className="p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-700 text-sm">
            {feedback}
          </div>
        )}
        {errorMsg && (
          <div data-testid="job-error-msg" className="p-3 rounded-lg bg-rose-50 border border-rose-200 text-rose-700 text-sm">
            {errorMsg}
          </div>
        )}

        <div className="grid md:grid-cols-12 gap-5">
          <div className="md:col-span-5 space-y-3" data-testid="jobs-list">
            {jobs.length === 0 ? (
              <div className="bg-white rounded-xl border border-slate-200 p-6 text-sm text-slate-500">
                No matching jobs found.
              </div>
            ) : (
              jobs.map((job) => (
                <div
                  key={job.id}
                  onClick={() => setSelectedJob(job)}
                  data-testid={`job-card-${job.id}`}
                  className={`cursor-pointer bg-white rounded-xl border p-4 shadow-sm transition ${
                    selectedJob?.id === job.id ? 'border-brand-600 ring-2 ring-brand-100' : 'border-slate-200 hover:border-slate-300'
                  }`}
                >
                  <h2 className="font-bold text-slate-900" data-testid={`job-title-${job.id}`}>
                    {job.title}
                  </h2>
                  <p className="text-sm text-slate-700">{job.company}</p>
                  <p className="text-xs text-slate-500 mt-1 flex items-center gap-1">
                    <MapPin className="w-3.5 h-3.5" />
                    {job.location} &bull; {job.job_type}
                  </p>
                  {job.applied && (
                    <span
                      data-testid={`job-status-${job.id}`}
                      className="inline-block mt-2 px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-700 text-xs font-semibold"
                    >
                      {job.application_status}
                    </span>
                  )}
                </div>
              ))
            )}
          </div>

          <div className="md:col-span-7">
            {selectedJob && (
              <div className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm" data-testid="job-details-panel">
                <div className="flex items-start justify-between gap-4">
                  <div>
                    <h2 className="text-2xl font-bold text-slate-900" data-testid="job-detail-title">
                      {selectedJob.title}
                    </h2>
                    <p className="text-slate-700 font-medium mt-1">
                      {selectedJob.company} &bull; {selectedJob.location}
                    </p>
                    <span className="inline-flex items-center gap-1 mt-2 px-2.5 py-1 rounded-md bg-slate-100 text-slate-700 text-xs font-medium">
                      <Briefcase className="w-3.5 h-3.5" />
                      {selectedJob.job_type}
                    </span>
                  </div>

                  <button
                    onClick={() => handleApply(selectedJob.id)}
                    data-testid="apply-job-btn"
                    className={`px-5 py-2.5 rounded-lg text-sm font-semibold transition ${
                      selectedJob.applied
                        ? 'bg-emerald-600 text-white hover:bg-emerald-700'
                        : 'bg-brand-600 text-white hover:bg-brand-700'
                    }`}
                  >
                    {selectedJob.applied ? 'Applied' : 'Apply Now'}
                  </button>
                </div>

                {selectedJob.applied && (
                  <div
                    data-testid="job-application-status"
                    className="mt-4 p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-700 text-sm font-medium"
                  >
                    Application Status: {selectedJob.application_status}
                  </div>
                )}

                <div className="mt-6 pt-5 border-t border-slate-100">
                  <h3 className="font-bold text-slate-900 mb-2">About the Job</h3>
                  <p className="text-sm text-slate-700 leading-relaxed whitespace-pre-line">
                    {selectedJob.description}
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
