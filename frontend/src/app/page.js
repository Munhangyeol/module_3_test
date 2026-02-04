import MainLayout from '@/components/layout/MainLayout';
import StatsCard from '@/components/dashboard/StatsCard';
import RecentActivity from '@/components/dashboard/RecentActivity';
import { dashboardStats } from '@/lib/mockData';
import { FileText, Shield, AlertTriangle, Activity } from 'lucide-react';

export default function DashboardPage() {
  return (
    <MainLayout>
      <div className="space-y-6">
        {/* 통계 카드 그리드 */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <StatsCard
            icon={FileText}
            value={dashboardStats.totalLogs}
            label="전체 로그 수"
            variant="primary"
          />
          <StatsCard
            icon={Shield}
            value={dashboardStats.blockedIPs}
            label="차단된 IP"
            variant="danger"
          />
          <StatsCard
            icon={AlertTriangle}
            value={dashboardStats.todayWarnings}
            label="금일 경고"
            variant="warning"
          />
          <StatsCard
            icon={Activity}
            value={1}
            label="시스템 상태"
            variant="success"
          />
        </div>

        {/* 최근 활동 */}
        <RecentActivity />
      </div>
    </MainLayout>
  );
}
