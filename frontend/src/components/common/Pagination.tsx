import React from 'react';

export interface PaginationProps {
  currentPage: number;
  totalPages: number;
  totalItems: number;
  pageSize: number;
  onPageChange: (page: number) => void;
  onPageSizeChange?: (size: number) => void;
  pageSizeOptions?: number[];
  loading?: boolean;
  className?: string;
  itemName?: string;
}

export const Pagination: React.FC<PaginationProps> = ({
  currentPage,
  totalPages,
  totalItems,
  pageSize,
  onPageChange,
  onPageSizeChange,
  pageSizeOptions = [10, 25, 50, 100],
  loading = false,
  className = '',
  itemName = 'records',
}) => {
  if (totalItems <= 0) {
    return null;
  }

  const safeTotalPages = Math.max(1, totalPages);
  const safeCurrentPage = Math.min(Math.max(1, currentPage), safeTotalPages);
  const startItem = (safeCurrentPage - 1) * pageSize + 1;
  const endItem = Math.min(safeCurrentPage * pageSize, totalItems);

  // Generate page pill range with ellipsis
  const getPageNumbers = (): (number | string)[] => {
    if (safeTotalPages <= 7) {
      return Array.from({ length: safeTotalPages }, (_, i) => i + 1);
    }
    if (safeCurrentPage <= 4) {
      return [1, 2, 3, 4, 5, '...', safeTotalPages];
    }
    if (safeCurrentPage >= safeTotalPages - 3) {
      return [1, '...', safeTotalPages - 4, safeTotalPages - 3, safeTotalPages - 2, safeTotalPages - 1, safeTotalPages];
    }
    return [1, '...', safeCurrentPage - 1, safeCurrentPage, safeCurrentPage + 1, '...', safeTotalPages];
  };

  const pages = getPageNumbers();

  return (
    <nav
      className={`kafal-pagination-container ${className} ${loading ? 'loading' : ''}`}
      aria-label="Table pagination navigation"
    >
      <div className="pagination-info">
        <span className="pagination-summary">
          Showing <strong>{startItem.toLocaleString()}</strong>–<strong>{endItem.toLocaleString()}</strong> of{' '}
          <strong>{totalItems.toLocaleString()}</strong> {itemName}
        </span>

        {onPageSizeChange && (
          <div className="pagination-size-selector">
            <label htmlFor="pagination-page-size" className="size-label">
              Per page:
            </label>
            <select
              id="pagination-page-size"
              value={pageSize}
              disabled={loading}
              onChange={(e) => onPageSizeChange(Number(e.target.value))}
              className="size-select"
            >
              {pageSizeOptions.map((opt) => (
                <option key={opt} value={opt}>
                  {opt}
                </option>
              ))}
            </select>
          </div>
        )}
      </div>

      <div className="pagination-controls">
        <button
          type="button"
          onClick={() => onPageChange(1)}
          disabled={safeCurrentPage === 1 || loading}
          className="pagination-nav-btn"
          title="First page"
          aria-label="Go to first page"
        >
          «
        </button>
        <button
          type="button"
          onClick={() => onPageChange(safeCurrentPage - 1)}
          disabled={safeCurrentPage === 1 || loading}
          className="pagination-nav-btn"
          title="Previous page"
          aria-label="Go to previous page"
        >
          ‹ Prev
        </button>

        <div className="pagination-pages">
          {pages.map((p, idx) =>
            typeof p === 'number' ? (
              <button
                key={`page-${p}`}
                type="button"
                onClick={() => onPageChange(p)}
                disabled={loading}
                className={`pagination-page-btn ${p === safeCurrentPage ? 'active' : ''}`}
                aria-current={p === safeCurrentPage ? 'page' : undefined}
                aria-label={`Page ${p}`}
              >
                {p}
              </button>
            ) : (
              <span key={`ellipsis-${idx}`} className="pagination-ellipsis" aria-hidden="true">
                …
              </span>
            )
          )}
        </div>

        <button
          type="button"
          onClick={() => onPageChange(safeCurrentPage + 1)}
          disabled={safeCurrentPage === safeTotalPages || loading}
          className="pagination-nav-btn"
          title="Next page"
          aria-label="Go to next page"
        >
          Next ›
        </button>
        <button
          type="button"
          onClick={() => onPageChange(safeTotalPages)}
          disabled={safeCurrentPage === safeTotalPages || loading}
          className="pagination-nav-btn"
          title="Last page"
          aria-label="Go to last page"
        >
          »
        </button>
      </div>
    </nav>
  );
};
