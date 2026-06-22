import { useState } from 'react';
import { User, Mail, Lock, Save, AlertCircle, CheckCircle } from 'lucide-react';
import api from '../../api/axios';
import { useAuth } from '../../context/AuthContext';
import toast from 'react-hot-toast';

export default function Profile() {
  const { user, updateUser } = useAuth();
  const [form, setForm] = useState({
    name: user?.name || '',
    email: user?.email || '',
    password: '',
    confirm: '',
  });
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (form.password && form.password !== form.confirm) {
      setError('Passwords do not match');
      return;
    }
    setSaving(true);
    setError('');
    try {
      const payload = { name: form.name, email: form.email };
      if (form.password) payload.password = form.password;
      const { data } = await api.put('/api/auth/profile', payload);
      updateUser(data);
      toast.success('Profile updated!');
      setForm((prev) => ({ ...prev, password: '', confirm: '' }));
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to update profile');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="page-container py-8 animate-fade-in max-w-2xl">
      <h1 className="text-3xl font-bold text-white mb-8">Profile Settings</h1>

      {/* Avatar */}
      <div className="card p-6 mb-6 flex items-center gap-5">
        <div className="w-20 h-20 bg-gradient-to-br from-primary-600 to-accent-500 rounded-2xl flex items-center justify-center text-4xl font-bold text-white flex-shrink-0">
          {user?.name?.[0]?.toUpperCase()}
        </div>
        <div>
          <h2 className="text-xl font-bold text-white">{user?.name}</h2>
          <p className="text-gray-500">{user?.email}</p>
          <span className="mt-2 badge bg-primary-600/20 text-primary-400 border border-primary-600/30">
            {user?.role === 'admin' ? '🛡️ Admin' : '👤 Customer'}
          </span>
        </div>
      </div>

      {/* Form */}
      <div className="card p-6">
        <h2 className="font-bold text-white mb-5">Edit Information</h2>

        {error && (
          <div className="flex items-center gap-3 p-3 mb-5 bg-red-500/10 border border-red-500/20 rounded-xl">
            <AlertCircle size={16} className="text-red-400" />
            <p className="text-sm text-red-400">{error}</p>
          </div>
        )}

        <form onSubmit={handleSubmit} id="profile-form" className="space-y-5">
          <div>
            <label className="label" htmlFor="profile-name">
              <span className="flex items-center gap-2"><User size={14} /> Full Name</span>
            </label>
            <input
              id="profile-name"
              name="name"
              type="text"
              className="input-field"
              value={form.name}
              onChange={handleChange}
              required
            />
          </div>

          <div>
            <label className="label" htmlFor="profile-email">
              <span className="flex items-center gap-2"><Mail size={14} /> Email Address</span>
            </label>
            <input
              id="profile-email"
              name="email"
              type="email"
              className="input-field"
              value={form.email}
              onChange={handleChange}
              required
            />
          </div>

          <div className="pt-4 border-t border-white/[0.06]">
            <h3 className="text-sm font-semibold text-gray-400 mb-4 flex items-center gap-2">
              <Lock size={14} /> Change Password (optional)
            </h3>
            <div className="space-y-4">
              <div>
                <label className="label" htmlFor="profile-password">New Password</label>
                <input
                  id="profile-password"
                  name="password"
                  type="password"
                  className="input-field"
                  placeholder="Leave blank to keep current"
                  value={form.password}
                  onChange={handleChange}
                />
              </div>
              {form.password && (
                <div>
                  <label className="label" htmlFor="profile-confirm">Confirm New Password</label>
                  <div className="relative">
                    <input
                      id="profile-confirm"
                      name="confirm"
                      type="password"
                      className="input-field pr-10"
                      placeholder="Confirm new password"
                      value={form.confirm}
                      onChange={handleChange}
                    />
                    {form.confirm && (
                      <span className="absolute right-3 top-1/2 -translate-y-1/2">
                        {form.password === form.confirm
                          ? <CheckCircle size={18} className="text-green-400" />
                          : <AlertCircle size={18} className="text-red-400" />}
                      </span>
                    )}
                  </div>
                </div>
              )}
            </div>
          </div>

          <button
            id="profile-save-btn"
            type="submit"
            disabled={saving}
            className="btn-primary w-full justify-center py-3.5"
          >
            {saving ? (
              <span className="flex items-center gap-2">
                <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                Saving...
              </span>
            ) : (
              <>
                <Save size={18} /> Save Changes
              </>
            )}
          </button>
        </form>
      </div>
    </div>
  );
}
