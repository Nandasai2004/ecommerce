import { Link } from 'react-router-dom';
import { ShoppingCart, Star, Package } from 'lucide-react';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';

export default function ProductCard({ product }) {
  const { addToCart, loading } = useCart();
  const { isAuthenticated } = useAuth();

  const handleAddToCart = (e) => {
    e.preventDefault();
    if (!isAuthenticated) {
      window.location.href = '/login';
      return;
    }
    addToCart(product.id);
  };

  return (
    <Link to={`/products/${product.id}`} className="card-hover group block">
      {/* Image */}
      <div className="relative overflow-hidden rounded-t-2xl aspect-square bg-dark-700">
        {product.image_url ? (
          <img
            src={product.image_url}
            alt={product.name}
            className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
            onError={(e) => { e.target.style.display = 'none'; e.target.nextSibling.style.display = 'flex'; }}
          />
        ) : null}
        <div className={`${product.image_url ? 'hidden' : 'flex'} w-full h-full items-center justify-center`}>
          <Package size={48} className="text-gray-600" />
        </div>

        {/* Stock badge */}
        {product.stock <= 5 && product.stock > 0 && (
          <span className="absolute top-3 left-3 px-2 py-1 bg-orange-500/90 backdrop-blur-sm text-white text-xs font-semibold rounded-lg">
            Only {product.stock} left
          </span>
        )}
        {product.stock === 0 && (
          <div className="absolute inset-0 bg-dark-900/60 flex items-center justify-center">
            <span className="px-3 py-1.5 bg-dark-800/90 text-gray-400 text-sm font-semibold rounded-lg">Out of Stock</span>
          </div>
        )}

        {/* Category tag */}
        {product.category?.name && (
          <span className="absolute top-3 right-3 px-2 py-1 glass text-xs font-medium text-gray-300 rounded-lg">
            {product.category.name}
          </span>
        )}
      </div>

      {/* Content */}
      <div className="p-4">
        <h3 className="font-semibold text-white text-sm leading-tight line-clamp-2 mb-2 group-hover:text-primary-400 transition-colors">
          {product.name}
        </h3>
        <p className="text-gray-500 text-xs line-clamp-2 mb-3">{product.description}</p>

        <div className="flex items-center justify-between">
          <span className="text-xl font-bold text-white">${product.price.toFixed(2)}</span>

          <button
            onClick={handleAddToCart}
            disabled={loading || product.stock === 0}
            className="flex items-center gap-1.5 px-3 py-2 bg-primary-600 hover:bg-primary-500 disabled:bg-dark-600 disabled:cursor-not-allowed text-white text-sm font-semibold rounded-lg transition-all duration-200 hover:-translate-y-0.5 active:translate-y-0"
          >
            <ShoppingCart size={15} />
            <span>Add</span>
          </button>
        </div>
      </div>
    </Link>
  );
}
