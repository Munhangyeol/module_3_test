# 🚀 방화벽 모니터링 시스템 실행 가이드

## 빠른 실행 (2개 터미널 필요)

### 터미널 1: 백엔드 실행

```powershell
# backend 디렉토리로 이동
cd C:\Claude-code\module_3\backend

# Python 의존성 설치 (처음 한 번만)
pip install -r requirements.txt

# 백엔드 서버 실행 (포트 8000)
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**성공하면 다음과 같이 표시됩니다:**
```
✓ Database initialized successfully
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 터미널 2: 프론트엔드 실행

```powershell
# frontend 디렉토리로 이동
cd C:\Claude-code\module_3\frontend

# Node.js 의존성 설치 (처음 한 번만)
npm install

# 프론트엔드 개발 서버 실행 (포트 3000)
npm run dev
```

**성공하면 다음과 같이 표시됩니다:**
```
  ▲ Next.js 14.0.0
  - Local:        http://localhost:3000
```

## 🌐 접속하기

### 프론트엔드 (메인 UI)
**http://localhost:3000**

대시보드에서 다음을 확인할 수 있습니다:
- 📊 실시간 통계
- 📋 최근 로그 활동
- 🚨 보안 경고
- 🎨 깔끔한 Tailwind CSS UI

### 백엔드 API 문서
**http://localhost:8000/docs**

Swagger UI에서 API를 테스트할 수 있습니다:
- 로그 조회/생성/삭제
- 사용자 관리
- 알림 설정
- IP 차단 관리

## 📦 초기 데이터 추가 (선택사항)

백엔드가 실행 중일 때, PowerShell에서:

```powershell
# 테스트 로그 추가
Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/logs/" -ContentType "application/json" -Body '{
  "timestamp": "2026-02-04T15:30:00",
  "source_ip": "192.168.1.105",
  "destination_ip": "10.0.0.1",
  "source_port": 54321,
  "destination_port": 443,
  "protocol": "TCP",
  "action": "blocked",
  "severity": "danger",
  "message": "의심스러운 접근 시도 차단",
  "country": "Unknown",
  "threat_type": "Suspicious Activity"
}'

# 통계 확인
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/logs/statistics"
```

또는 브라우저에서:
1. http://localhost:8000/docs 접속
2. `POST /api/v1/logs/` 클릭
3. "Try it out" 버튼 클릭
4. 예제 데이터 입력 후 "Execute"

## 🎯 구현된 기능

### 프론트엔드 (Next.js + Tailwind CSS)
✅ 대시보드 - 통계 카드 4개
✅ 최근 활동 - 실시간 로그 표시
✅ 반응형 레이아웃
✅ 사이드바 네비게이션
✅ Badge 컴포넌트 (severity 표시)
✅ Mock 데이터로 UI 미리보기 가능

### 백엔드 (FastAPI + SQLite)
✅ RESTful API (20+ endpoints)
✅ SQLite 데이터베이스 (5개 테이블)
✅ CORS 설정 (프론트엔드 연동 준비)
✅ 페이지네이션
✅ 필터링 (action, severity, IP)
✅ 통계 API (대시보드용)
✅ 자동 API 문서

## 🔍 문제 해결

### Python이 없는 경우
1. https://www.python.org/downloads/ 에서 Python 3.9+ 설치
2. 설치 시 "Add Python to PATH" 체크

### Node.js가 없는 경우
1. https://nodejs.org/ 에서 LTS 버전 설치
2. 설치 후 터미널 재시작

### 포트가 이미 사용 중인 경우

**백엔드 포트 변경:**
```powershell
python -m uvicorn app.main:app --reload --port 8001
```

**프론트엔드 포트 변경:**
```powershell
npm run dev -- -p 3001
```

### 백엔드 없이 프론트엔드만 보기

프론트엔드는 mock 데이터로 동작하므로 백엔드 없이도 UI를 볼 수 있습니다:

```powershell
cd C:\Claude-code\module_3\frontend
npm install
npm run dev
```

http://localhost:3000 접속하면 샘플 데이터로 채워진 UI를 볼 수 있습니다.

## 🎨 UI 스크린샷 위치

프론트엔드 화면:
- **대시보드**: http://localhost:3000 (메인 페이지)
- **통계 카드**: 총 로그, 차단 IP, 오늘의 경고, 시스템 상태
- **최근 활동**: 실시간 로그 목록 with severity badges

백엔드 API 문서:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📝 다음 단계

1. **테스트 데이터 추가**: 위의 PowerShell 명령으로 로그 생성
2. **프론트엔드-백엔드 연동**: API 클라이언트 구현 (다음 Feature)
3. **인증 구현**: JWT 토큰 기반 로그인
4. **실시간 기능**: WebSocket으로 실시간 로그 스트리밍

---

**지금 바로 실행하려면:**

1. PowerShell 또는 CMD 2개 창을 엽니다
2. 첫 번째 창에서 백엔드 실행
3. 두 번째 창에서 프론트엔드 실행
4. 브라우저에서 http://localhost:3000 접속

**즐거운 개발 되세요! 🚀**
