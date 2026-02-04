export default function Card({ title, children, className = '' }) {
  return (
    <div className={`admin-card ${className}`}>
      {title && (
        <h3 className="text-lg font-semibold mb-4 text-gray-800">{title}</h3>
      )}
      <div>{children}</div>
    </div>
  );
}
