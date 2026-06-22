import { Trash2, Plus, Minus, Package } from 'lucide-react';
import { useCart } from '../context/CartContext';

export default function CartItem({ item }) {
  const { updateQuantity, removeFromCart, loading } = useCart();

  return (
    <div className="card p-4 flex gap-4 animate-fade-in">
      {/* Product image */}
      <div className="w-20 h-20 rounded-xl overflow-hidden bg-dark-700 flex-shrink-0">
        {item.product?.image_url ? (
          <img src={item.product.image_url} alt={item.product?.name} className="w-full h-full object-cover" />
        ) : (
          <div className="w-full h-full flex items-center justify-center">
            <Package size={28} className="text-gray-600" />
          </div>
        )}
      </div>

      {/* Info */}
      <div className="flex-1 min-w-0">
        <h4 className="font-semibold text-white text-sm line-clamp-1">{item.product?.name}</h4>
        <p className="text-xs text-gray-500 mt-0.5">{item.product?.category?.name}</p>
        <p className="text-primary-400 font-bold mt-1">${item.product?.price?.toFixed(2)}</p>
      </div>

      {/* Quantity controls + delete */}
      <div className="flex flex-col items-end justify-between">
        <button
          onClick={() => removeFromCart(item.id)}
          disabled={loading}
          className="p-1.5 text-gray-600 hover:text-red-400 hover:bg-red-500/10 rounded-lg transition-all"
        >
          <Trash2 size={16} />
        </button>

        <div className="flex items-center gap-2 bg-dark-700 rounded-xl p-1">
          <button
            onClick={() => updateQuantity(item.id, item.quantity - 1)}
            disabled={loading}
            className="w-7 h-7 flex items-center justify-center rounded-lg hover:bg-dark-600 text-gray-300 hover:text-white transition-colors disabled:opacity-50"
          >
            <Minus size={14} />
          </button>
          <span className="text-sm font-semibold text-white w-6 text-center">{item.quantity}</span>
          <button
            onClick={() => updateQuantity(item.id, item.quantity + 1)}
            disabled={loading || item.quantity >= item.product?.stock}
            className="w-7 h-7 flex items-center justify-center rounded-lg hover:bg-dark-600 text-gray-300 hover:text-white transition-colors disabled:opacity-50"
          >
            <Plus size={14} />
          </button>
        </div>

        <p className="text-sm font-bold text-white">
          ${((item.product?.price || 0) * item.quantity).toFixed(2)}
        </p>
      </div>
    </div>
  );
}
