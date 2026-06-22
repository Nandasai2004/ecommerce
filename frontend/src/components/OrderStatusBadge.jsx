const STATUS_CONFIG = {
  pending: { label: 'Pending', className: 'badge-pending' },
  confirmed: { label: 'Confirmed', className: 'badge-confirmed' },
  processing: { label: 'Processing', className: 'badge-processing' },
  shipped: { label: 'Shipped', className: 'badge-shipped' },
  delivered: { label: 'Delivered', className: 'badge-delivered' },
  cancelled: { label: 'Cancelled', className: 'badge-cancelled' },
};

export default function OrderStatusBadge({ status }) {
  const config = STATUS_CONFIG[status] || { label: status, className: 'badge bg-gray-700 text-gray-300' };
  return <span className={config.className}>{config.label}</span>;
}
