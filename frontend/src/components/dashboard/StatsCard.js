export default function StatsCard({ icon: Icon, value, label, variant = 'primary' }) {
  const variants = {
    primary: 'text-primary-600 bg-primary-50',
    success: 'text-success-600 bg-success-50',
    warning: 'text-warning-600 bg-warning-50',
    danger: 'text-danger-600 bg-danger-50',
  };

  return (
    <div className="admin-card">
      <div className="flex items-center gap-4">
        <div className={`p-3 rounded-lg ${variants[variant] || variants.primary}`}>
          <Icon size={24} />
        </div>
        <div>
          <p className="text-2xl font-bold text-gray-900">{value.toLocaleString()}</p>
          <p className="text-sm text-gray-600">{label}</p>
        </div>
      </div>
    </div>
  );
}
