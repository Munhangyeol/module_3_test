# React Component Skill

프로젝트 구조와 모범 사례를 따라 새로운 React/Next.js 컴포넌트를 생성합니다.

## 사용법

```bash
/react-component [컴포넌트명] [컴포넌트타입]
```

## 매개변수

- `컴포넌트명`: 컴포넌트 이름 (예: LogTable, AlertCard)
- `컴포넌트타입`: 컴포넌트 유형 (기본값: "client", 옵션: "client", "server")

## 이 스킬이 하는 일

1. `frontend/src/components/`에 새로운 React 컴포넌트 생성
2. Next.js 14 App Router 규칙 준수
3. Tailwind CSS를 사용한 스타일링
4. 적절한 JavaScript 구조 포함
5. 클라이언트 컴포넌트에 "use client" 지시어 추가
6. 기본 props 및 상태 관리 템플릿 포함

## 컴포넌트 템플릿

### 클라이언트 컴포넌트 템플릿
```javascript
'use client';

import { useState } from 'react';

export default function ComponentName({ prop1, prop2 }) {
  const [state, setState] = useState(null);

  return (
    <div className="p-4">
      {/* 컴포넌트 내용 */}
    </div>
  );
}
```

### 서버 컴포넌트 템플릿
```javascript
export default async function ComponentName({ prop1, prop2 }) {
  // 서버 사이드 데이터 페칭

  return (
    <div className="p-4">
      {/* 컴포넌트 내용 */}
    </div>
  );
}
```

## 모범 사례

- 함수형 컴포넌트 사용
- 명명 규칙 준수: 컴포넌트 이름은 PascalCase
- Tailwind CSS 유틸리티 클래스 사용
- 컴포넌트는 집중적이고 재사용 가능하게 유지
- props 검증 주석 추가
- 시맨틱 HTML 요소 사용

## 예제

### 예제 1: 클라이언트 컴포넌트 생성
```bash
/react-component LogTable client
```

클라이언트 사이드 인터랙티브 기능을 가진 `frontend/src/components/LogTable.jsx` 생성

### 예제 2: 서버 컴포넌트 생성
```bash
/react-component DashboardStats server
```

서버 컴포넌트로 `frontend/src/components/DashboardStats.jsx` 생성

## 디렉토리 구조

```
frontend/src/components/
├── [ComponentName].jsx
└── [ComponentName].module.css (선택사항)
```

## 참고사항

- 컴포넌트는 기본적으로 `frontend/src/components/`에 생성됨
- 하위 디렉토리 지정 가능: `/react-component ui/Button client`
- 모든 컴포넌트는 JavaScript (.jsx) 사용
