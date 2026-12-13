import { useState, useEffect } from 'react';
import axios from 'axios';
import {
  Users,
  IndianRupee,
  TrendingUp,
  CheckCircle,
  PlusCircle,
  Trash2,
  LogOut,
  Phone,
} from 'lucide-react';
import './App.css';

const API_BASE = 'https://pawan-web-solutions-crm.onrender.com';

export default function App() {
  const [token, setToken] = useState(localStorage.getItem('crm_token') || '');
  const [isSignup, setIsSignup] = useState(false);
  const [authForm, setAuthForm] = useState({ full_name: '', email: '', password: '' });
  const [error, setError] = useState('');

  const [clients, setClients] = useState([]);
  const [stats, setStats] = useState({
    total_leads: 0,
    closed_deals: 0,
    total_revenue: 0,
    pipeline_value: 0,
  });

  const [newClient, setNewClient] = useState({
    business_name: '',
    contact_person: '',
    phone: '',
    service_type: 'Website + WhatsApp Integration',
    deal_value: 15000,
    status: 'New Lead',
    notes: '',
  });

  const authHeaders = {
    headers: { Authorization: 'Bearer ' + token },
  };

  useEffect(() => {
    if (token) {
      fetchDashboardData();
    }
  }, [token]);

  const fetchDashboardData = async () => {
    try {
      const [clientsRes, statsRes] = await Promise.all([
        axios.get(API_BASE + '/api/clients', authHeaders),
        axios.get(API_BASE + '/api/dashboard/stats', authHeaders),
      ]);
      setClients(clientsRes.data);
      setStats(statsRes.data);
    } catch (err) {
      if (err.response && err.response.status === 401) {
        handleLogout();
      }
    }
  };

  const handleAuthSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      if (isSignup) {
        await axios.post(API_BASE + '/api/auth/signup', authForm);
        setIsSignup(false);
        alert('Account ban gaya! Ab login karein.');
      } else {
        const formData = new URLSearchParams();
        formData.append('username', authForm.email);
        formData.append('password', authForm.password);

        const res = await axios.post(API_BASE + '/api/auth/login', formData);
        localStorage.setItem('crm_token', res.data.access_token);
        setToken(res.data.access_token);
      }
    } catch (err) {
      setError((err.response && err.response.data && err.response.data.detail) || 'Server se connect nahi ho paya.');
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('crm_token');
    setToken('');
    setClients([]);
  };

  const handleCreateClient = async (e) => {
    e.preventDefault();
    try {
      await axios.post(
        API_BASE + '/api/clients',
        { ...newClient, deal_value: Number(newClient.deal_value) },
        authHeaders
      );
      setNewClient({
        business_name: '',
        contact_person: '',
        phone: '',
        service_type: 'Website + WhatsApp Integration',
        deal_value: 15000,
        status: 'New Lead',
        notes: '',
      });
      fetchDashboardData();
    } catch (err) {
      alert('Client add karne mein error aaya.');
    }
  };

  const handleStatusChange = async (id, newStatus) => {
    try {
      await axios.put(API_BASE + '/api/clients/' + id, { status: newStatus }, authHeaders);
      fetchDashboardData();
    } catch (err) {
      alert('Status update failed');
    }
  };

  const handleDeleteClient = async (id) => {
    if (!window.confirm('Kya aap is client ko delete karna chahte hain?')) return;
    try {
      await axios.delete(API_BASE + '/api/clients/' + id, authHeaders);
      fetchDashboardData();
    } catch (err) {
      alert('Delete failed');
    }
  };

  if (!token) {
    return (
      <div className="auth-container">
        <div className="auth-card">
          <span className="brand-badge">Pawan Web Solutions</span>
          <h1>{isSignup ? 'Naya CRM Account Banayein' : 'CRM Dashboard Login'}</h1>
          <p>Apne leads, clinics aur gym clients ko ek jagah manage karein.</p>

          {error && <div className="error-box">{error}</div>}
          <form onSubmit={handleAuthSubmit}>
            {isSignup && (
              <div className="form-group">
                <label>Poora Naam</label>
                <input
                  type="text"
                  required
                  placeholder="Pawan Kumar"
                  value={authForm.full_name}
                  onChange={(e) => setAuthForm({ ...authForm, full_name: e.target.value })}
                />
              </div>
            )}
            <div className="form-group">
              <label>Email Address</label>
              <input
                type="email"
                required
                placeholder="Pawan@crm.com"
                value={authForm.email}
                onChange={(e) => setAuthForm({ ...authForm, email: e.target.value })}
              />
            </div>
            <div className="form-group">
              <label>Password</label>
              <input
                type="password"
                required
                placeholder="••••••••"
                value={authForm.password}
                onChange={(e) => setAuthForm({ ...authForm, password: e.target.value })}
              />
            </div>
            <button type="submit" className="btn-primary">
              {isSignup ? 'Signup Karein' : 'Login Karein'}
            </button>
          </form>

          <div className="toggle-auth">
            {isSignup ? 'Pehle se account hai? ' : 'Naya account chahiye? '}
            <span onClick={() => setIsSignup(!isSignup)}>
              {isSignup ? 'Login karein' : 'Signup karein'}
            </span>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="dashboard">
      <div className="topbar">
        <div>
          <h2>Pawan Web Solutions — CRM Pro</h2>
          <small style={{ color: '#94a3b8' }}>Live Full-Stack Client & Revenue Manager</small>
        </div>
        <button className="btn-logout" onClick={handleLogout}>
          <LogOut size={16} /> Logout
        </button>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <span><Users size={15} /> Total Leads</span>
          <h3>{stats.total_leads}</h3>
        </div>
        <div className="stat-card">
          <span><CheckCircle size={15} /> Closed Deals</span>
          <h3 style={{ color: '#4ade80' }}>{stats.closed_deals}</h3>
        </div>
        <div className="stat-card">
          <span><IndianRupee size={15} /> Total Revenue</span>
          <h3 style={{ color: '#38bdf8' }}>₹{stats.total_revenue.toLocaleString()}</h3>
        </div>
        <div className="stat-card">
          <span><TrendingUp size={15} /> Active Pipeline</span>
          <h3 style={{ color: '#fbbf24' }}>₹{stats.pipeline_value.toLocaleString()}</h3>
        </div>
      </div>

      <div className="main-grid">
        <div className="card">
          <h3><PlusCircle size={18} color="#38bdf8" /> Naya Client / Lead Jodein</h3>
          <form onSubmit={handleCreateClient}>
            <div className="form-group">
              <label>Business / Clinic / Gym Name</label>
              <input
                type="text"
                required
                placeholder="e.g. Apex Dental Clinic"
                value={newClient.business_name}
                onChange={(e) => setNewClient({ ...newClient, business_name: e.target.value })}
              />
            </div>
            <div className="form-group">
              <label>Owner / Contact Person</label>
              <input
                type="text"
                required
                placeholder="Dr. Verma"
                value={newClient.contact_person}
                onChange={(e) => setNewClient({ ...newClient, contact_person: e.target.value })}
              />
              </div>
            <div className="form-group">
              <label>WhatsApp / Phone Number</label>
              <input
                type="text"
                required
                placeholder="9876543210"
                value={newClient.phone}
                onChange={(e) => setNewClient({ ...newClient, phone: e.target.value })}
              />
            </div>
            <div className="form-group">
              <label>Service Package</label>
              <select
                value={newClient.service_type}
                onChange={(e) => setNewClient({ ...newClient, service_type: e.target.value })}
              >
                <option>Website + WhatsApp Integration</option>
                <option>Clinic Booking Website</option>
                <option>Gym Membership Landing Page</option>
                <option>Meta Ads + Website Combo</option>
              </select>
            </div>
            <div className="form-group">
              <label>Deal Value (₹)</label>
              <input
                type="number"
                required
                value={newClient.deal_value}
                onChange={(e) => setNewClient({ ...newClient, deal_value: e.target.value })}
              />
            </div>
            <div className="form-group">
              <label>Initial Status</label>
              <select
                value={newClient.status}
                onChange={(e) => setNewClient({ ...newClient, status: e.target.value })}
              >
                <option value="New Lead">New Lead</option>
                <option value="Contacted">Contacted</option>
                <option value="Closed">Closed</option>
                <option value="Lost">Lost</option>
              </select>
            </div>
            <button type="submit" className="btn-primary">
              Client Save Karein
            </button>
          </form>
        </div>

        <div className="card">
          <h3>Live Clients & Leads ({clients.length})</h3>
          {clients.length === 0 ? (
            <p style={{ color: '#94a3b8', padding: '20px 0' }}>
              Abhi koi client nahi hai. Left form se apna pehla lead add karein!
            </p>
          ) : (
            <div className="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th>Business & Contact</th>
                    <th>Service</th>
                    <th>Deal (₹)</th>
                    <th>Status</th>
                    <th>Action</th>
                  </tr>
                </thead>
                <tbody>
                  {clients.map((c) => (
                    <tr key={c.id}>
                      <td>
                        <strong>{c.business_name}</strong>
                        <div style={{ fontSize: '12px', color: '#94a3b8' }}>
                          {c.contact_person} • <Phone size={11} /> {c.phone}
                        </div>
                      </td>
                      <td>{c.service_type}</td>
                      <td><strong>₹{c.deal_value.toLocaleString()}</strong></td>
                      <td>
                        <select
                          className="status-select"
                          value={c.status}
                          onChange={(e) => handleStatusChange(c.id, e.target.value)}
                        >
                          <option value="New Lead">New Lead</option>
                          <option value="Contacted">Contacted</option>
                          <option value="Closed">Closed</option>
                          <option value="Lost">Lost</option>
                        </select>
                      </td>
                      <td>
                        <button
                          className="btn-delete"
                          onClick={() => handleDeleteClient(c.id)}
                          title="Delete Client"
                        >
                          <Trash2 size={15} />
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
