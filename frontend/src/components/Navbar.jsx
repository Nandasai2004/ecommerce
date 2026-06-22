import { Link, NavLink, useNavigate } from 'react-router-dom';
import { ShoppingCart, User, Menu, X, Shield, LogOut, Package } from 'lucide-react';
import { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';

export default function Navbar() {
  const { user, logout, isAdmin, isAuthenticated } = useAuth();
  const { cart } = useCart();
  const navigate = useNavigate();
  const [menuOpen, setMenuOpen] = useState(false);
  const [dropdownOpen, setDropdownOpen] = useState(false);

  const handleLogout = () => {
    logout();
    navigate('/');
    setDropdownOpen(false);
  };

  const navLinkClass = ({ isActive }) =>
    `text-sm font-medium transition-colors duration-200 ${
      isActive ? 'text-primary-400' : 'text-gray-400 hover:text-white'
    }`;

  return (
    <nav className="sticky top-0 z-50 border-b border-white/[0.06] bg-dark-900/80 backdrop-blur-xl">
      <div className="page-container">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link to="/" className="flex items-center gap-2">
            <div className="w-8 h-8 bg-gradient-to-br from-primary-500 to-accent-500 rounded-lg flex items-center justify-center">
              <Package size={18} className="text-white" />
            </div>
            <span className="text-xl font-bold gradient-text">ShopNova</span>
          </Link>

          {/* Desktop Nav */}
          <div className="hidden md:flex items-center gap-8">
            <NavLink to="/products" className={navLinkClass}>Products</NavLink>
            {isAdmin && (
              <NavLink to="/admin" className={navLinkClass}>
                <span className="flex items-center gap-1.5">
                  <Shield size={14} />
                  Admin
                </span>
              </NavLink>
            )}
          </div>

          {/* Right section */}
          <div className="flex items-center gap-3">
            {/* Cart */}
            {isAuthenticated && !isAdmin && (
              <Link to="/cart" className="relative p-2 rounded-lg hover:bg-white/5 transition-colors">
                <ShoppingCart size={22} className="text-gray-300" />
                {cart.total_items > 0 && (
                  <span className="absolute -top-1 -right-1 w-5 h-5 bg-primary-600 rounded-full text-[10px] font-bold flex items-center justify-center text-white">
                    {cart.total_items > 9 ? '9+' : cart.total_items}
                  </span>
                )}
              </Link>
            )}

            {/* User dropdown */}
            {isAuthenticated ? (
              <div className="relative">
                <button
                  onClick={() => setDropdownOpen(!dropdownOpen)}
                  className="flex items-center gap-2 px-3 py-2 rounded-xl hover:bg-white/5 transition-colors"
                >
                  <div className="w-8 h-8 bg-gradient-to-br from-primary-600 to-accent-500 rounded-full flex items-center justify-center text-white text-sm font-semibold">
                    {user?.name?.[0]?.toUpperCase()}
                  </div>
                  <span className="hidden sm:block text-sm font-medium text-gray-300 max-w-[120px] truncate">
                    {user?.name}
                  </span>
                </button>

                {dropdownOpen && (
                  <div className="absolute right-0 mt-2 w-52 card py-1 shadow-2xl animate-fade-in">
                    <div className="px-4 py-3 border-b border-white/[0.06]">
                      <p className="text-sm font-semibold text-white truncate">{user?.name}</p>
                      <p className="text-xs text-gray-500 truncate">{user?.email}</p>
                    </div>
                    {!isAdmin && (
                      <>
                        <Link to="/profile" onClick={() => setDropdownOpen(false)}
                          className="flex items-center gap-3 px-4 py-2.5 text-sm text-gray-300 hover:bg-white/5 hover:text-white transition-colors">
                          <User size={16} /> Profile
                        </Link>
                        <Link to="/orders" onClick={() => setDropdownOpen(false)}
                          className="flex items-center gap-3 px-4 py-2.5 text-sm text-gray-300 hover:bg-white/5 hover:text-white transition-colors">
                          <Package size={16} /> My Orders
                        </Link>
                      </>
                    )}
                    <button onClick={handleLogout}
                      className="w-full flex items-center gap-3 px-4 py-2.5 text-sm text-red-400 hover:bg-white/5 transition-colors">
                      <LogOut size={16} /> Sign Out
                    </button>
                  </div>
                )}
              </div>
            ) : (
              <div className="flex items-center gap-2">
                <Link to="/login" className="btn-ghost text-sm py-2">Sign In</Link>
                <Link to="/register" className="btn-primary text-sm py-2 px-4">Get Started</Link>
              </div>
            )}

            {/* Mobile menu */}
            <button className="md:hidden p-2 rounded-lg hover:bg-white/5" onClick={() => setMenuOpen(!menuOpen)}>
              {menuOpen ? <X size={22} className="text-gray-300" /> : <Menu size={22} className="text-gray-300" />}
            </button>
          </div>
        </div>

        {/* Mobile menu dropdown */}
        {menuOpen && (
          <div className="md:hidden border-t border-white/[0.06] py-4 space-y-2 animate-fade-in">
            <NavLink to="/products" className="block px-3 py-2 text-gray-300 hover:text-white" onClick={() => setMenuOpen(false)}>Products</NavLink>
            {isAdmin && <NavLink to="/admin" className="block px-3 py-2 text-gray-300 hover:text-white" onClick={() => setMenuOpen(false)}>Admin Dashboard</NavLink>}
          </div>
        )}
      </div>

      {/* Close dropdown on outside click */}
      {dropdownOpen && <div className="fixed inset-0 z-[-1]" onClick={() => setDropdownOpen(false)} />}
    </nav>
  );
}
