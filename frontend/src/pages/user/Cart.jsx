import { Link, useNavigate } from 'react-router-dom';
import { ShoppingBag, ArrowRight, ShoppingCart } from 'lucide-react';
import { useCart } from '../../context/CartContext';
import CartItem from '../../components/CartItem';
import LoadingSpinner from '../../components/LoadingSpinner';

export default function Cart() {
  const { cart, loading } = useCart();
  const navigate = useNavigate();

  if (loading) return <div className="page-container py-16"><LoadingSpinner text="Loading cart..." /></div>;

  return (
    <div className="page-container py-8 animate-fade-in">
      <h1 className="text-3xl font-bold text-white mb-8">Your Cart</h1>

      {cart.items.length === 0 ? (
        <div className="text-center py-20">
          <ShoppingCart size={64} className="mx-auto text-gray-700 mb-4" />
          <h3 className="text-xl font-semibold text-white mb-2">Your cart is empty</h3>
          <p className="text-gray-500 mb-8">Start adding products you love</p>
          <Link to="/products" id="cart-shop-btn" className="btn-primary">
            Browse Products <ArrowRight size={18} />
          </Link>
        </div>
      ) : (
        <div className="flex flex-col lg:flex-row gap-8">
          {/* Cart Items */}
          <div className="flex-1 space-y-4">
            <p className="text-sm text-gray-500 mb-4">{cart.total_items} item{cart.total_items !== 1 ? 's' : ''} in your cart</p>
            {cart.items.map((item) => (
              <CartItem key={item.id} item={item} />
            ))}
          </div>

          {/* Order Summary */}
          <div className="lg:w-80 flex-shrink-0">
            <div className="card p-6 sticky top-24">
              <h3 className="text-lg font-bold text-white mb-6">Order Summary</h3>

              <div className="space-y-3 mb-6">
                <div className="flex justify-between text-sm">
                  <span className="text-gray-400">Subtotal ({cart.total_items} items)</span>
                  <span className="text-white font-medium">${cart.total_amount.toFixed(2)}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-400">Shipping</span>
                  <span className="text-green-400 font-medium">
                    {cart.total_amount >= 50 ? 'Free' : '$5.99'}
                  </span>
                </div>
                {cart.total_amount < 50 && (
                  <p className="text-xs text-gray-600">
                    Add ${(50 - cart.total_amount).toFixed(2)} more for free shipping
                  </p>
                )}
                <div className="border-t border-white/[0.06] pt-3 flex justify-between">
                  <span className="font-semibold text-white">Total</span>
                  <span className="font-bold text-xl text-white">
                    ${(cart.total_amount + (cart.total_amount >= 50 ? 0 : 5.99)).toFixed(2)}
                  </span>
                </div>
              </div>

              <button
                id="checkout-btn"
                onClick={() => navigate('/checkout')}
                className="btn-primary w-full justify-center py-4"
              >
                Proceed to Checkout
                <ArrowRight size={18} />
              </button>

              <Link to="/products" className="block text-center text-sm text-gray-500 hover:text-gray-300 mt-4 transition-colors">
                Continue Shopping
              </Link>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
