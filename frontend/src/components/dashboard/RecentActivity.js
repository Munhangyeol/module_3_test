import Badge from '@/components/ui/Badge';
import { recentActivity } from '@/lib/mockData';

export default function RecentActivity() {
  return (
    <div className="admin-card">
      <h3 className="text-lg font-semibold mb-4 text-gray-800">최근 활동</h3>
      <div className="space-y-3">
        {recentActivity.map((log) => (
          <div
            key={log.id}
            className="flex items-center justify-between p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
          >
            <div className="flex-1">
              <div className="flex items-center gap-3 mb-1">
                <span className="text-sm font-medium text-gray-900">
                  {log.sourceIp}
                </span>
                <Badge variant={log.severity}>
                  {log.action === 'blocked' ? '차단됨' : '허용됨'}
                </Badge>
              </div>
              <p className="text-sm text-gray-600">{log.message}</p>
            </div>
            <div className="text-xs text-gray-500 ml-4">{log.timestamp}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
