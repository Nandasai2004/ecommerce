import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { ArrowRight, Zap, Shield, Truck, RotateCcw, ShoppingBag } from 'lucide-react';
import api from '../../api/axios';
import ProductCard from '../../components/ProductCard';
import LoadingSpinner from '../../components/LoadingSpinner';

const FEATURES = [
  { icon: Zap, title: 'Fast Delivery', desc: 'Free shipping on orders over $50' },
  { icon: Shield, title: 'Secure Payments', desc: 'Your data is always protected' },
  { icon: RotateCcw, title: 'Easy Returns', desc: '30-day hassle-free returns' },
  { icon: Truck, title: 'Track Orders', desc: 'Real-time order tracking' },
];

export default function Home() {
  const [featured, setFeatured] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [prodRes, catRes] = await Promise.all([
          api.get('/api/products?page=1&page_size=8&sort_by=newest'),
          api.get('/api/categories'),
        ]);
        setFeatured(prodRes.data.products);
        setCategories(catRes.data);
      } catch {
        // Silently fail
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  return (
    <div className="animate-fade-in">
      {/* Hero Section */}
      <section className="relative overflow-hidden min-h-[70vh] flex items-center">
        <div className="absolute inset-0 bg-hero-gradient" />
        <div className="absolute inset-0 pointer-events-none overflow-hidden">
          <div className="absolute top-20 left-10 w-72 h-72 bg-primary-600/20 rounded-full blur-3xl animate-pulse-slow" />
          <div className="absolute bottom-20 right-10 w-96 h-96 bg-accent-500/15 rounded-full blur-3xl animate-pulse-slow" style={{ animationDelay: '1.5s' }} />
          <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-primary-900/20 rounded-full blur-3xl" />
        </div>

        <div className="page-container relative z-10 py-24">
          <div className="max-w-2xl">
            <div className="inline-flex items-center gap-2 px-4 py-2 glass rounded-full mb-6 text-sm font-medium text-primary-400">
              <Zap size={14} />
              New arrivals every week
            </div>
            <h1 className="text-5xl sm:text-6xl lg:text-7xl font-black text-white leading-tight mb-6">
              Shop the{' '}
              <span className="gradient-text">Future</span>{' '}
              of Retail
            </h1>
            <p className="text-lg text-gray-400 leading-relaxed mb-8 max-w-lg">
              Discover thousands of premium products with lightning-fast delivery, 
              secure payments, and a shopping experience like no other.
            </p>
            <div className="flex flex-wrap gap-4">
              <Link to="/products" id="hero-shop-now" className="btn-primary text-base px-8 py-4">
                Shop Now
                <ArrowRight size={18} />
              </Link>
              <Link to="/register" className="btn-secondary text-base px-8 py-4">
                Join Free
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-16 border-b border-white/[0.06]">
        <div className="page-container">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
            {FEATURES.map(({ icon: Icon, title, desc }) => (
              <div key={title} className="flex items-start gap-4">
                <div className="w-10 h-10 bg-primary-600/20 rounded-xl flex items-center justify-center flex-shrink-0">
                  <Icon size={20} className="text-primary-400" />
                </div>
                <div>
                  <h3 className="font-semibold text-white text-sm">{title}</h3>
                  <p className="text-xs text-gray-500 mt-0.5">{desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Categories */}
      {categories.length > 0 && (
        <section className="py-16">
          <div className="page-container">
            <div className="flex items-center justify-between mb-8">
              <h2 className="text-2xl font-bold text-white">Shop by Category</h2>
              <Link to="/products" className="text-sm text-primary-400 hover:text-primary-300 flex items-center gap-1">
                View all <ArrowRight size={14} />
              </Link>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-4">
              {categories.map((cat) => (
                <Link
                  key={cat.id}
                  to={`/products?category=${cat.id}`}
                  className="group card-hover p-5 text-center"
                >
                  <div className="w-12 h-12 mx-auto mb-3 bg-gradient-to-br from-primary-600/30 to-accent-500/20 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
                    <ShoppingBag size={22} className="text-primary-400" />
                  </div>
                  <p className="text-sm font-semibold text-white">{cat.name}</p>
                  <p className="text-xs text-gray-600 mt-1 line-clamp-1">{cat.description}</p>
                </Link>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* Featured Products */}
      <section className="py-16">
        <div className="page-container">
          <div className="flex items-center justify-between mb-8">
            <div>
              <h2 className="text-2xl font-bold text-white">Featured Products</h2>
              <p className="text-gray-500 text-sm mt-1">Handpicked for you</p>
            </div>
            <Link to="/products" className="btn-secondary text-sm py-2 px-4">
              View all
              <ArrowRight size={14} />
            </Link>
          </div>

          {loading ? (
            <LoadingSpinner text="Loading products..." />
          ) : (
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
              {featured.map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
          )}
        </div>
      </section>

      {/* CTA Banner */}
      <section className="py-16">
        <div className="page-container">
          <div className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-primary-900 to-dark-700 border border-primary-600/30 p-10 text-center">
            <div className="absolute inset-0 pointer-events-none">
              <div className="absolute top-0 left-0 w-64 h-64 bg-primary-600/20 rounded-full blur-3xl" />
              <div className="absolute bottom-0 right-0 w-64 h-64 bg-accent-500/10 rounded-full blur-3xl" />
            </div>
            <div className="relative">
              <h2 className="text-3xl font-bold text-white mb-3">Ready to start shopping?</h2>
              <p className="text-gray-400 mb-8">Join over 10,000 satisfied customers today.</p>
              <Link to="/register" className="btn-primary text-base px-8 py-4">
                Create Free Account <ArrowRight size={18} />
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
