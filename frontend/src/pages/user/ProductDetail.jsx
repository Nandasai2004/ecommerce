import { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { ShoppingCart, Package, ArrowLeft, Tag, CheckCircle, XCircle, Plus, Minus } from 'lucide-react';
import api from '../../api/axios';
import { useCart } from '../../context/CartContext';
import { useAuth } from '../../context/AuthContext';
import LoadingSpinner from '../../components/LoadingSpinner';

export default function ProductDetail() {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [quantity, setQuantity] = useState(1);
  const { addToCart, loading: cartLoading } = useCart();
  const { isAuthenticated } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    api.get(`/api/products/${id}`)
      .then(({ data }) => setProduct(data))
      .catch(() => navigate('/products'))
      .finally(() => setLoading(false));
  }, [id, navigate]);

  const handleAddToCart = async () => {
    if (!isAuthenticated) { navigate('/login'); return; }
    const success = await addToCart(product.id, quantity);
    if (success) navigate('/cart');
  };

  if (loading) return <div className="page-container py-16"><LoadingSpinner text="Loading product..." /></div>;
  if (!product) return null;

  const inStock = product.stock > 0;

  return (
    <div className="page-container py-8 animate-fade-in">
      {/* Breadcrumb */}
      <div className="flex items-center gap-2 text-sm text-gray-500 mb-8">
        <Link to="/products" className="hover:text-white flex items-center gap-1">
          <ArrowLeft size={14} /> Products
        </Link>
        <span>/</span>
        <span className="text-gray-300 truncate">{product.name}</span>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
        {/* Image */}
        <div className="aspect-square rounded-3xl overflow-hidden bg-dark-800 border border-white/[0.06]">
          {product.image_url ? (
            <img src={product.image_url} alt={product.name} className="w-full h-full object-cover" />
          ) : (
            <div className="w-full h-full flex items-center justify-center">
              <Package size={80} className="text-gray-600" />
            </div>
          )}
        </div>

        {/* Info */}
        <div className="flex flex-col justify-center">
          {product.category?.name && (
            <span className="inline-flex items-center gap-1.5 text-sm text-primary-400 font-medium mb-3">
              <Tag size={14} />
              {product.category.name}
            </span>
          )}

          <h1 className="text-3xl font-bold text-white mb-4">{product.name}</h1>

          <div className="flex items-center gap-3 mb-6">
            <span className="text-4xl font-black text-white">${product.price.toFixed(2)}</span>
          </div>

          <p className="text-gray-400 leading-relaxed mb-8">{product.description}</p>

          {/* Stock status */}
          <div className="flex items-center gap-2 mb-6">
            {inStock ? (
              <>
                <CheckCircle size={16} className="text-green-400" />
                <span className="text-sm text-green-400 font-medium">
                  {product.stock <= 10 ? `Only ${product.stock} in stock` : 'In Stock'}
                </span>
              </>
            ) : (
              <>
                <XCircle size={16} className="text-red-400" />
                <span className="text-sm text-red-400 font-medium">Out of Stock</span>
              </>
            )}
          </div>

          {/* Quantity selector */}
          {inStock && (
            <div className="flex items-center gap-4 mb-6">
              <span className="text-sm text-gray-400 font-medium">Quantity:</span>
              <div className="flex items-center gap-3 bg-dark-700 rounded-xl p-1.5">
                <button
                  onClick={() => setQuantity(Math.max(1, quantity - 1))}
                  className="w-8 h-8 flex items-center justify-center rounded-lg hover:bg-dark-600 text-gray-300 hover:text-white transition-colors"
                >
                  <Minus size={14} />
                </button>
                <span className="text-white font-semibold w-8 text-center">{quantity}</span>
                <button
                  onClick={() => setQuantity(Math.min(product.stock, quantity + 1))}
                  className="w-8 h-8 flex items-center justify-center rounded-lg hover:bg-dark-600 text-gray-300 hover:text-white transition-colors"
                >
                  <Plus size={14} />
                </button>
              </div>
            </div>
          )}

          {/* Subtotal */}
          {inStock && quantity > 1 && (
            <p className="text-sm text-gray-500 mb-4">
              Subtotal: <span className="text-white font-semibold">${(product.price * quantity).toFixed(2)}</span>
            </p>
          )}

          {/* Actions */}
          <div className="flex gap-4">
            <button
              id="add-to-cart-btn"
              onClick={handleAddToCart}
              disabled={!inStock || cartLoading}
              className="btn-primary flex-1 justify-center py-4 text-base disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <ShoppingCart size={20} />
              {cartLoading ? 'Adding...' : inStock ? 'Add to Cart' : 'Out of Stock'}
            </button>
          </div>

          {/* Trust badges */}
          <div className="grid grid-cols-3 gap-3 mt-8 pt-8 border-t border-white/[0.06]">
            {[
              { label: 'Free Returns', sub: '30-day policy' },
              { label: 'Secure Payment', sub: 'SSL encrypted' },
              { label: 'Fast Delivery', sub: '2-5 business days' },
            ].map((badge) => (
              <div key={badge.label} className="text-center p-3 glass rounded-xl">
                <p className="text-xs font-semibold text-white">{badge.label}</p>
                <p className="text-xs text-gray-500 mt-0.5">{badge.sub}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
