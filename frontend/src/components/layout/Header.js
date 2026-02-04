export default function Header() {
  return (
    <header className="bg-white border-b border-gray-200 h-16 fixed top-0 left-64 right-0 z-10">
      <div className="h-full px-6 flex items-center justify-between">
        <h1 className="text-xl font-semibold text-gray-800">
          방화벽 로그 모니터링
        </h1>
        <div className="flex items-center gap-4">
          <span className="text-sm text-gray-600">관리자</span>
        </div>
      </div>
    </header>
  );
}
