import { ChevronLeft, ChevronRight } from 'lucide-react';

export default function Pagination({ currentPage, totalPages, onPageChange }) {
  if (totalPages <= 1) return null;

  const pages = Array.from({ length: totalPages }, (_, i) => i + 1);
  const visiblePages = pages.filter(
    (p) => p === 1 || p === totalPages || Math.abs(p - currentPage) <= 1
  );

  const renderPage = (page, idx) => {
    const prev = visiblePages[idx - 1];
    const showEllipsis = prev && page - prev > 1;
    return (
      <span key={page} className="flex items-center gap-1">
        {showEllipsis && <span className="text-gray-600 px-1">…</span>}
        <button
          onClick={() => onPageChange(page)}
          className={`w-9 h-9 rounded-lg text-sm font-medium transition-all ${
            currentPage === page
              ? 'bg-primary-600 text-white shadow-lg shadow-primary-900/30'
              : 'text-gray-400 hover:bg-dark-600 hover:text-white'
          }`}
        >
          {page}
        </button>
      </span>
    );
  };

  return (
    <div className="flex items-center justify-center gap-2 mt-8">
      <button
        onClick={() => onPageChange(currentPage - 1)}
        disabled={currentPage === 1}
        className="w-9 h-9 flex items-center justify-center rounded-lg text-gray-400 hover:bg-dark-600 hover:text-white disabled:opacity-30 disabled:cursor-not-allowed transition-all"
      >
        <ChevronLeft size={18} />
      </button>
      {visiblePages.map(renderPage)}
      <button
        onClick={() => onPageChange(currentPage + 1)}
        disabled={currentPage === totalPages}
        className="w-9 h-9 flex items-center justify-center rounded-lg text-gray-400 hover:bg-dark-600 hover:text-white disabled:opacity-30 disabled:cursor-not-allowed transition-all"
      >
        <ChevronRight size={18} />
      </button>
    </div>
  );
}
