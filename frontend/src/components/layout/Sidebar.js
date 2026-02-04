'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { Home, List, BarChart3, Settings } from 'lucide-react';

const menuItems = [
  { name: '대시보드', path: '/', icon: Home },
  { name: '로그', path: '/logs', icon: List },
  { name: '분석', path: '/analysis', icon: BarChart3 },
  { name: '설정', path: '/settings', icon: Settings },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-64 bg-white border-r border-gray-200 h-screen fixed left-0 top-0">
      <div className="p-6">
        <h2 className="text-xl font-bold text-gray-800">FW Monitor</h2>
      </div>
      <nav className="px-4 space-y-1">
        {menuItems.map((item) => {
          const Icon = item.icon;
          const isActive = pathname === item.path;
          return (
            <Link
              key={item.path}
              href={item.path}
              className={`nav-link ${
                isActive ? 'nav-link-active' : 'nav-link-inactive'
              }`}
            >
              <Icon size={20} />
              <span>{item.name}</span>
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
