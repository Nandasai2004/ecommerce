import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, Package, MapPin, Calendar, Hash } from 'lucide-react';
import api from '../../api/axios';
import OrderStatusBadge from '../../components/OrderStatusBadge';
import LoadingSpinner from '../../components/LoadingSpinner';

const STATUS_STEPS = ['pending', 'confirmed', 'processing', 'shipped', 'delivered'];

export default function OrderDetail() {
  const { id } = useParams();
  const [order, setOrder] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get(`/api/orders/${id}`)
      .then(({ data }) => setOrder(data))
      .finally(() => setLoading(false));
  }, [id]);

  if (loading) return <div className="page-container py-16"><LoadingSpinner text="Loading order..." /></div>;
  if (!order) return <div className="page-container py-16 text-center text-gray-500">Order not found</div>;

  const currentStep = STATUS_STEPS.indexOf(order.status);

  return (
    <div className="page-container py-8 animate-fade-in">
      <div className="flex items-center gap-3 mb-8">
        <Link to="/orders" className="text-gray-500 hover:text-white transition-colors">
          <ArrowLeft size={20} />
        </Link>
        <div>
          <h1 className="text-2xl font-bold text-white">{order.order_number}</h1>
          <p className="text-gray-500 text-sm mt-0.5">
            Placed on {new Date(order.order_date).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })}
          </p>
        </div>
        <div className="ml-auto">
          <OrderStatusBadge status={order.status} />
        </div>
      </div>

      {/* Order Tracking Timeline */}
      {order.status !== 'cancelled' && (
        <div className="card p-6 mb-6">
          <h2 className="font-bold text-white mb-6">Order Tracking</h2>
          <div className="flex items-center">
            {STATUS_STEPS.map((step, idx) => (
              <div key={step} className="flex items-center flex-1 last:flex-none">
                <div className="flex flex-col items-center">
                  <div className={`w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold transition-colors ${
                    idx <= currentStep ? 'bg-primary-600 text-white' : 'bg-dark-700 text-gray-600'
                  }`}>
                    {idx < currentStep ? '✓' : idx + 1}
                  </div>
                  <p className={`text-xs mt-2 capitalize hidden sm:block ${idx <= currentStep ? 'text-primary-400' : 'text-gray-600'}`}>
                    {step}
                  </p>
                </div>
                {idx < STATUS_STEPS.length - 1 && (
                  <div className={`flex-1 h-0.5 mx-2 ${idx < currentStep ? 'bg-primary-600' : 'bg-dark-700'}`} />
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Order Items */}
        <div className="lg:col-span-2 space-y-4">
          <div className="card p-6">
            <h2 className="font-bold text-white mb-5 flex items-center gap-2">
              <Package size={18} className="text-primary-400" />
              Order Items ({order.items?.length || 0})
            </h2>
            <div className="space-y-4">
              {order.items?.map((item) => (
                <div key={item.id} className="flex gap-4">
                  <div className="w-16 h-16 rounded-xl overflow-hidden bg-dark-700 flex-shrink-0">
                    {item.product?.image_url ? (
                      <img src={item.product.image_url} alt={item.product?.name} className="w-full h-full object-cover" />
                    ) : (
                      <div className="w-full h-full flex items-center justify-center">
                        <Package size={24} className="text-gray-600" />
                      </div>
                    )}
                  </div>
                  <div className="flex-1 min-w-0">
                    <Link to={`/products/${item.product_id}`} className="font-semibold text-white hover:text-primary-400 transition-colors line-clamp-1">
                      {item.product?.name || 'Product'}
                    </Link>
                    <p className="text-sm text-gray-500 mt-1">
                      ${item.price.toFixed(2)} × {item.quantity}
                    </p>
                  </div>
                  <p className="font-bold text-white flex-shrink-0">
                    ${(item.price * item.quantity).toFixed(2)}
                  </p>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Order Info */}
        <div className="space-y-4">
          <div className="card p-5">
            <h3 className="font-bold text-white mb-4">Order Details</h3>
            <div className="space-y-3">
              <div className="flex items-start gap-3">
                <Hash size={16} className="text-gray-500 mt-0.5" />
                <div>
                  <p className="text-xs text-gray-500">Order Number</p>
                  <p className="text-sm font-medium text-white">{order.order_number}</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <Calendar size={16} className="text-gray-500 mt-0.5" />
                <div>
                  <p className="text-xs text-gray-500">Order Date</p>
                  <p className="text-sm font-medium text-white">
                    {new Date(order.order_date).toLocaleDateString()}
                  </p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <MapPin size={16} className="text-gray-500 mt-0.5" />
                <div>
                  <p className="text-xs text-gray-500">Shipping Address</p>
                  <p className="text-sm font-medium text-white">{order.shipping_address}</p>
                </div>
              </div>
            </div>
          </div>

          <div className="card p-5">
            <h3 className="font-bold text-white mb-4">Payment Summary</h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between">
                <span className="text-gray-400">Subtotal</span>
                <span className="text-white">${order.total_amount.toFixed(2)}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-400">Shipping</span>
                <span className="text-green-400">Free</span>
              </div>
              <div className="flex justify-between font-bold pt-2 border-t border-white/[0.06]">
                <span className="text-white">Total</span>
                <span className="text-white text-base">${order.total_amount.toFixed(2)}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
