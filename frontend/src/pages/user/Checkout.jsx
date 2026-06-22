import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { MapPin, Package, CheckCircle } from 'lucide-react';
import api from '../../api/axios';
import { useCart } from '../../context/CartContext';
import LoadingSpinner from '../../components/LoadingSpinner';
import toast from 'react-hot-toast';

export default function Checkout() {
  const { cart, clearCart } = useCart();
  const navigate = useNavigate();
  const [submitting, setSubmitting] = useState(false);
  const [address, setAddress] = useState({
    street: '', city: '', state: '', zip: '', country: 'US',
  });

  const shippingFee = cart.total_amount >= 50 ? 0 : 5.99;
  const total = cart.total_amount + shippingFee;

  const handleChange = (e) => setAddress({ ...address, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (cart.items.length === 0) { toast.error('Your cart is empty'); return; }
    setSubmitting(true);
    try {
      const shippingAddress = `${address.street}, ${address.city}, ${address.state} ${address.zip}, ${address.country}`;
      const { data } = await api.post('/api/orders', { shipping_address: shippingAddress });
      clearCart();
      toast.success(`Order ${data.order_number} placed!`);
      navigate(`/orders/${data.id}`);
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Failed to place order');
    } finally {
      setSubmitting(false);
    }
  };

  if (cart.items.length === 0) {
    navigate('/cart');
    return null;
  }

  return (
    <div className="page-container py-8 animate-fade-in">
      <h1 className="text-3xl font-bold text-white mb-8">Checkout</h1>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Form */}
        <div className="lg:col-span-2">
          <form onSubmit={handleSubmit} id="checkout-form" className="space-y-6">
            {/* Shipping Address */}
            <div className="card p-6">
              <h2 className="text-lg font-bold text-white mb-5 flex items-center gap-2">
                <MapPin size={20} className="text-primary-400" />
                Shipping Address
              </h2>
              <div className="space-y-4">
                <div>
                  <label className="label" htmlFor="checkout-street">Street Address</label>
                  <input
                    id="checkout-street"
                    name="street"
                    type="text"
                    className="input-field"
                    placeholder="123 Main St"
                    value={address.street}
                    onChange={handleChange}
                    required
                  />
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="label" htmlFor="checkout-city">City</label>
                    <input
                      id="checkout-city"
                      name="city"
                      type="text"
                      className="input-field"
                      placeholder="New York"
                      value={address.city}
                      onChange={handleChange}
                      required
                    />
                  </div>
                  <div>
                    <label className="label" htmlFor="checkout-state">State</label>
                    <input
                      id="checkout-state"
                      name="state"
                      type="text"
                      className="input-field"
                      placeholder="NY"
                      value={address.state}
                      onChange={handleChange}
                      required
                    />
                  </div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="label" htmlFor="checkout-zip">ZIP Code</label>
                    <input
                      id="checkout-zip"
                      name="zip"
                      type="text"
                      className="input-field"
                      placeholder="10001"
                      value={address.zip}
                      onChange={handleChange}
                      required
                    />
                  </div>
                  <div>
                    <label className="label" htmlFor="checkout-country">Country</label>
                    <input
                      id="checkout-country"
                      name="country"
                      type="text"
                      className="input-field"
                      placeholder="US"
                      value={address.country}
                      onChange={handleChange}
                      required
                    />
                  </div>
                </div>
              </div>
            </div>

            {/* Payment note */}
            <div className="card p-6">
              <h2 className="text-lg font-bold text-white mb-3 flex items-center gap-2">
                <CheckCircle size={20} className="text-primary-400" />
                Payment
              </h2>
              <div className="p-4 bg-primary-600/10 border border-primary-600/20 rounded-xl">
                <p className="text-sm text-primary-300">
                  🔒 This is a demo application. No real payment is processed. Clicking "Place Order" will create a mock order.
                </p>
              </div>
            </div>

            <button
              id="place-order-btn"
              type="submit"
              disabled={submitting}
              className="btn-primary w-full justify-center py-4 text-base"
            >
              {submitting ? (
                <span className="flex items-center gap-2">
                  <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                  Placing Order...
                </span>
              ) : `Place Order — $${total.toFixed(2)}`}
            </button>
          </form>
        </div>

        {/* Order Summary */}
        <div className="lg:col-span-1">
          <div className="card p-6 sticky top-24">
            <h3 className="text-lg font-bold text-white mb-5 flex items-center gap-2">
              <Package size={18} className="text-primary-400" />
              Order Summary
            </h3>
            <div className="space-y-3 max-h-64 overflow-y-auto mb-5">
              {cart.items.map((item) => (
                <div key={item.id} className="flex gap-3">
                  <div className="w-12 h-12 rounded-lg overflow-hidden bg-dark-700 flex-shrink-0">
                    {item.product?.image_url && (
                      <img src={item.product.image_url} alt={item.product?.name} className="w-full h-full object-cover" />
                    )}
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm text-white font-medium line-clamp-1">{item.product?.name}</p>
                    <p className="text-xs text-gray-500">Qty: {item.quantity}</p>
                  </div>
                  <p className="text-sm font-semibold text-white flex-shrink-0">
                    ${((item.product?.price || 0) * item.quantity).toFixed(2)}
                  </p>
                </div>
              ))}
            </div>
            <div className="border-t border-white/[0.06] pt-4 space-y-2">
              <div className="flex justify-between text-sm">
                <span className="text-gray-400">Subtotal</span>
                <span className="text-white">${cart.total_amount.toFixed(2)}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-gray-400">Shipping</span>
                <span className={shippingFee === 0 ? 'text-green-400' : 'text-white'}>
                  {shippingFee === 0 ? 'Free' : `$${shippingFee.toFixed(2)}`}
                </span>
              </div>
              <div className="flex justify-between font-bold text-white pt-2 border-t border-white/[0.06]">
                <span>Total</span>
                <span className="text-xl">${total.toFixed(2)}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
