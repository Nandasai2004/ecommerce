import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Users, Package, ShoppingBag, DollarSign, TrendingUp, Clock } from 'lucide-react';
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import api from '../../api/axios';
import OrderStatusBadge from '../../components/OrderStatusBadge';
import LoadingSpinner from '../../components/LoadingSpinner';

const MOCK_CHART = [
  { month: 'Jan', revenue: 4200 }, { month: 'Feb', revenue: 5800 }, { month: 'Mar', revenue: 4900 },
  { month: 'Apr', revenue: 7200 }, { month: 'May', revenue: 6800 }, { month: 'Jun', revenue: 9100 },
];

export default function AdminDashboard() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get('/api/admin/dashboard')
      .then(({ data }) => setStats(data))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingSpinner text="Loading dashboard..." />;

  const STAT_CARDS = [
    { label: 'Total Revenue', value: `$${stats?.total_revenue?.toFixed(2) || '0.00'}`, icon: DollarSign, color: 'text-green-400', bg: 'bg-green-500/10' },
    { label: 'Total Orders', value: stats?.total_orders || 0, icon: ShoppingBag, color: 'text-blue-400', bg: 'bg-blue-500/10' },
    { label: 'Total Products', value: stats?.total_products || 0, icon: Package, color: 'text-purple-400', bg: 'bg-purple-500/10' },
    { label: 'Total Users', value: stats?.total_users || 0, icon: Users, color: 'text-orange-400', bg: 'bg-orange-500/10' },
  ];

  return (
    <div className="animate-fade-in">
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold text-white">Dashboard</h1>
          <p className="text-gray-500 text-sm mt-1">Welcome back, Admin!</p>
        </div>
        {stats?.pending_orders > 0 && (
          <div className="flex items-center gap-2 px-4 py-2 bg-yellow-500/10 border border-yellow-500/20 rounded-xl">
            <Clock size={16} className="text-yellow-400" />
            <span className="text-sm text-yellow-400 font-medium">
              {stats.pending_orders} pending order{stats.pending_orders !== 1 ? 's' : ''}
            </span>
          </div>
        )}
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 mb-8">
        {STAT_CARDS.map(({ label, value, icon: Icon, color, bg }) => (
          <div key={label} className="card p-6">
            <div className="flex items-center justify-between mb-4">
              <div className={`w-12 h-12 ${bg} rounded-xl flex items-center justify-center`}>
                <Icon size={22} className={color} />
              </div>
              <TrendingUp size={16} className="text-gray-700" />
            </div>
            <p className="text-2xl font-black text-white mb-1">{value}</p>
            <p className="text-sm text-gray-500">{label}</p>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Revenue Chart */}
        <div className="lg:col-span-2 card p-6">
          <h2 className="font-bold text-white mb-6">Revenue Overview</h2>
          <ResponsiveContainer width="100%" height={220}>
            <AreaChart data={MOCK_CHART}>
              <defs>
                <linearGradient id="revGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#3d5eff" stopOpacity={0.3} />
                  <stop offset="95%" stopColor="#3d5eff" stopOpacity={0} />
                </linearGradient>
              </defs>
              <XAxis dataKey="month" stroke="#374151" tick={{ fill: '#6b7280', fontSize: 12 }} />
              <YAxis stroke="#374151" tick={{ fill: '#6b7280', fontSize: 12 }} />
              <Tooltip
                contentStyle={{ backgroundColor: '#1a1a2e', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '12px', color: '#fff' }}
                formatter={(v) => [`$${v}`, 'Revenue']}
              />
              <Area type="monotone" dataKey="revenue" stroke="#3d5eff" fill="url(#revGrad)" strokeWidth={2} />
            </AreaChart>
          </ResponsiveContainer>
        </div>

        {/* Top Products */}
        <div className="card p-6">
          <h2 className="font-bold text-white mb-4">Top Selling Products</h2>
          {stats?.top_products?.length === 0 ? (
            <p className="text-gray-600 text-sm text-center py-8">No sales data yet</p>
          ) : (
            <div className="space-y-3">
              {stats?.top_products?.map((p, idx) => (
                <div key={p.id} className="flex items-center gap-3">
                  <span className="text-sm font-bold text-gray-600 w-5">#{idx + 1}</span>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-white line-clamp-1">{p.name}</p>
                    <p className="text-xs text-gray-500">{p.total_sold} sold</p>
                  </div>
                  <p className="text-sm font-semibold text-primary-400 flex-shrink-0">${p.price}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      {/* Recent Orders */}
      <div className="card mt-6">
        <div className="flex items-center justify-between p-6 border-b border-white/[0.06]">
          <h2 className="font-bold text-white">Recent Orders</h2>
          <Link to="/admin/orders" className="text-sm text-primary-400 hover:text-primary-300">View all</Link>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-white/[0.06]">
                {['Order', 'Customer', 'Amount', 'Status', 'Date'].map((h) => (
                  <th key={h} className="text-left px-6 py-3 text-xs font-semibold text-gray-500 uppercase tracking-wide">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {stats?.recent_orders?.slice(0, 8).map((order) => (
                <tr key={order.id} className="border-b border-white/[0.04] hover:bg-white/[0.02] transition-colors">
                  <td className="px-6 py-4 text-sm font-medium text-white">{order.order_number}</td>
                  <td className="px-6 py-4 text-sm text-gray-400">User #{order.user_id}</td>
                  <td className="px-6 py-4 text-sm font-semibold text-white">${order.total_amount.toFixed(2)}</td>
                  <td className="px-6 py-4"><OrderStatusBadge status={order.status} /></td>
                  <td className="px-6 py-4 text-sm text-gray-500">{new Date(order.order_date).toLocaleDateString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {(!stats?.recent_orders || stats.recent_orders.length === 0) && (
            <p className="text-center text-gray-600 py-8 text-sm">No orders yet</p>
          )}
        </div>
      </div>
    </div>
  );
}
