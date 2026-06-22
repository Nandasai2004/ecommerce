import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Package, ArrowRight, ShoppingBag } from 'lucide-react';
import api from '../../api/axios';
import OrderStatusBadge from '../../components/OrderStatusBadge';
import LoadingSpinner from '../../components/LoadingSpinner';

export default function OrderHistory() {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get('/api/orders')
      .then(({ data }) => setOrders(data.orders))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <div className="page-container py-16"><LoadingSpinner text="Loading orders..." /></div>;

  return (
    <div className="page-container py-8 animate-fade-in">
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold text-white">My Orders</h1>
          <p className="text-gray-500 text-sm mt-1">{orders.length} total orders</p>
        </div>
        <Link to="/products" className="btn-secondary text-sm py-2 px-4">
          <ShoppingBag size={16} />
          Continue Shopping
        </Link>
      </div>

      {orders.length === 0 ? (
        <div className="text-center py-20">
          <Package size={64} className="mx-auto text-gray-700 mb-4" />
          <h3 className="text-xl font-semibold text-white mb-2">No orders yet</h3>
          <p className="text-gray-500 mb-8">Your order history will appear here</p>
          <Link to="/products" className="btn-primary">
            Start Shopping <ArrowRight size={18} />
          </Link>
        </div>
      ) : (
        <div className="space-y-4">
          {orders.map((order) => (
            <Link
              key={order.id}
              to={`/orders/${order.id}`}
              id={`order-${order.id}`}
              className="card-hover p-5 flex flex-col sm:flex-row sm:items-center gap-4 block"
            >
              <div className="flex-shrink-0 w-12 h-12 bg-primary-600/20 rounded-xl flex items-center justify-center">
                <Package size={22} className="text-primary-400" />
              </div>
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-3 mb-1">
                  <h3 className="font-bold text-white">{order.order_number}</h3>
                  <OrderStatusBadge status={order.status} />
                </div>
                <p className="text-sm text-gray-500">
                  {new Date(order.order_date).toLocaleDateString('en-US', {
                    year: 'numeric', month: 'long', day: 'numeric',
                  })}
                  &nbsp;•&nbsp;
                  {order.items?.length || 0} item{order.items?.length !== 1 ? 's' : ''}
                </p>
              </div>
              <div className="text-right flex-shrink-0">
                <p className="text-xl font-bold text-white">${order.total_amount.toFixed(2)}</p>
                <p className="text-xs text-primary-400 mt-1 flex items-center gap-1 justify-end">
                  View details <ArrowRight size={12} />
                </p>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
