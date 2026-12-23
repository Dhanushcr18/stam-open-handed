import React from 'react';
import { Link } from 'react-router-dom';
import { Briefcase, MessageSquare, ShieldCheck, Users } from 'lucide-react';
import Navbar from '../components/Navbar';

export default function LandingPage() {
  const features = [
    {
      icon: Users,
      title: 'Professional Network',
      desc: 'Connect with engineers, recruiters, and industry peers across India and globally.',
    },
    {
      icon: Briefcase,
      title: 'Curated Job Board',
      desc: 'Search roles by title or location, apply in one click, and track application status.',
    },
    {
      icon: MessageSquare,
      title: 'Real-Time Messaging',
      desc: 'Start direct conversations with your connections with persistent message history.',
    },
    {
      icon: ShieldCheck,
      title: 'Verified Profiles & Admin',
      desc: 'Showcase your experience, education, and skills with full platform moderation.',
    },
  ];

  return (
    <div className="min-h-screen bg-slate-50" data-testid="landing-page">
      <Navbar />
      <main className="max-w-7xl mx-auto px-4 py-16">
        <section className="grid lg:grid-cols-2 gap-12 items-center">
          <div>
            <span className="inline-block px-3 py-1 rounded-full bg-brand-100 text-brand-700 text-xs font-semibold tracking-wide uppercase mb-4">
              Welcome to ProConnect
            </span>
            <h1 className="text-4xl sm:text-5xl font-extrabold text-slate-900 leading-tight" data-testid="hero-heading">
              Build your career, connect with peers, and discover opportunities.
            </h1>
            <p className="mt-5 text-lg text-slate-600 leading-relaxed">
              ProConnect is a modern professional networking platform designed for developers, analysts,
              and teams to share insights, grow meaningful connections, and land their next role.
            </p>
            <div className="mt-8 flex flex-wrap gap-4">
              <Link
                to="/register"
                data-testid="hero-signup-btn"
                className="px-6 py-3 rounded-xl bg-brand-600 hover:bg-brand-700 text-white font-semibold shadow-md transition"
              >
                Get Started – Sign Up
              </Link>
              <Link
                to="/login"
                data-testid="hero-login-btn"
                className="px-6 py-3 rounded-xl border border-slate-300 bg-white hover:bg-slate-50 text-slate-800 font-semibold transition"
              >
                Sign In to Account
              </Link>
            </div>
          </div>

          <div className="bg-white rounded-2xl border border-slate-200 shadow-lg p-6 sm:p-8">
            <div className="grid sm:grid-cols-2 gap-5">
              {features.map((f) => {
                const Icon = f.icon;
                return (
                  <div key={f.title} className="p-4 rounded-xl bg-slate-50 border border-slate-100">
                    <div className="w-10 h-10 rounded-lg bg-brand-100 text-brand-600 flex items-center justify-center mb-3">
                      <Icon className="w-5 h-5" />
                    </div>
                    <h3 className="font-bold text-slate-900">{f.title}</h3>
                    <p className="mt-1 text-sm text-slate-600">{f.desc}</p>
                  </div>
                );
              })}
            </div>
          </div>
        </section>
      </main>
    </div>
  );
}
