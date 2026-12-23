import React from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import {
  Bell,
  Briefcase,
  Home,
  LogOut,
  MessageSquare,
  Shield,
  User,
  Users,
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import Logo from './Logo';

export default function Navbar() {
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const navItems = [
    { to: '/feed', label: 'Home', icon: Home, testId: 'nav-home' },
    { to: '/network', label: 'My Network', icon: Users, testId: 'nav-network' },
    { to: '/jobs', label: 'Jobs', icon: Briefcase, testId: 'nav-jobs' },
    { to: '/messaging', label: 'Messaging', icon: MessageSquare, testId: 'nav-messaging' },
    { to: '/notifications', label: 'Notifications', icon: Bell, testId: 'nav-notifications' },
    { to: `/profile/${user?.id}`, label: 'Profile', icon: User, testId: 'nav-profile' },
  ];

  if (user?.role === 'admin') {
    navItems.push({ to: '/admin', label: 'Admin', icon: Shield, testId: 'nav-admin' });
  }

  return (
    <nav className="sticky top-0 z-40 bg-white border-b border-slate-200 shadow-sm" data-testid="main-navbar">
      <div className="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between gap-4">
        <Link to={user ? '/feed' : '/'}>
          <Logo />
        </Link>

        {user ? (
          <div className="flex items-center gap-1 sm:gap-3 overflow-x-auto">
            {navItems.map((item) => {
              const Icon = item.icon;
              const active = location.pathname.startsWith(item.to.split('/').slice(0, 2).join('/'));
              return (
                <Link
                  key={item.to}
                  to={item.to}
                  data-testid={item.testId}
                  className={`flex flex-col items-center px-3 py-1.5 rounded-lg text-xs font-medium transition ${
                    active
                      ? 'text-brand-600 bg-brand-50'
                      : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'
                  }`}
                >
                  <Icon className="w-5 h-5" />
                  <span className="hidden md:inline mt-0.5">{item.label}</span>
                </Link>
              );
            })}
            <button
              onClick={handleLogout}
              data-testid="nav-logout"
              className="flex flex-col items-center px-3 py-1.5 rounded-lg text-xs font-medium text-rose-600 hover:bg-rose-50 transition"
            >
              <LogOut className="w-5 h-5" />
              <span className="hidden md:inline mt-0.5">Logout</span>
            </button>
          </div>
        ) : (
          <div className="flex items-center gap-3">
            <Link
              to="/login"
              data-testid="landing-nav-login"
              className="px-4 py-2 text-sm font-semibold text-brand-600 hover:bg-brand-50 rounded-lg transition"
            >
              Sign In
            </Link>
            <Link
              to="/register"
              data-testid="landing-nav-register"
              className="px-4 py-2 text-sm font-semibold text-white bg-brand-600 hover:bg-brand-700 rounded-lg shadow-sm transition"
            >
              Join Now
            </Link>
          </div>
        )}
      </div>
    </nav>
  );
}
