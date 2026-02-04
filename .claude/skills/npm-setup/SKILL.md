# NPM Setup Skill

Next.js 프론트엔드를 위한 npm 패키지 설치 및 설정을 수행합니다.

## 사용법

```bash
/npm-setup [패키지명] [목적]
```

## 매개변수

- `패키지명`: 설치할 NPM 패키지 (예: axios, recharts, date-fns)
- `목적`: 패키지가 필요한 이유에 대한 간단한 설명

## 이 스킬이 하는 일

1. `frontend/` 디렉토리로 이동
2. 지정된 npm 패키지 설치
3. 필요한 경우 기본 설정 생성
4. 주석으로 사용 예제 추가
5. 관련 import 문 업데이트
6. 버전 호환성 확인

## 이 프로젝트에서 자주 사용하는 패키지

### UI & 스타일링
- `@headlessui/react` - 스타일이 없는 접근 가능한 UI 컴포넌트
- `@heroicons/react` - 아이콘 라이브러리
- `clsx` - 조건부 className 유틸리티
- `tailwind-merge` - Tailwind 클래스 병합

### 데이터 페칭 & 상태
- `axios` - HTTP 클라이언트 (fetch 대안)
- `swr` - 데이터 페칭 훅
- `@tanstack/react-query` - 비동기 상태 관리
- `zustand` - 경량 상태 관리

### 차트 & 시각화
- `recharts` - 차트 라이브러리
- `chart.js` with `react-chartjs-2` - Canvas 기반 차트
- `d3` - 데이터 시각화

### 날짜 & 시간
- `date-fns` - 모던 날짜 유틸리티 라이브러리
- `dayjs` - 경량 날짜 라이브러리

### 폼 & 검증
- `react-hook-form` - 폼 관리
- `zod` - 스키마 검증
- `yup` - 객체 스키마 검증

### 테이블
- `@tanstack/react-table` - 헤드리스 테이블 라이브러리

## 설치 명령어

### 개발 의존성
```bash
npm install --save-dev [패키지명]
```

### 프로덕션 의존성
```bash
npm install [패키지명]
```

## 설정 예제

### 예제 1: Recharts (로그 시각화용)
```bash
/npm-setup recharts "로그 통계 시각화를 위한 차트 라이브러리"
```

recharts를 설치하고 사용 예제 생성:
```javascript
// frontend/src/components/LogChart.jsx
'use client';

import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

export default function LogChart({ data }) {
  return (
    <LineChart width={600} height={300} data={data}>
      <CartesianGrid strokeDasharray="3 3" />
      <XAxis dataKey="time" />
      <YAxis />
      <Tooltip />
      <Legend />
      <Line type="monotone" dataKey="count" stroke="#8884d8" />
    </LineChart>
  );
}
```

### 예제 2: React Hook Form (설정 폼용)
```bash
/npm-setup react-hook-form "관리자 설정을 위한 폼 관리"
```

react-hook-form을 설치하고 사용 예제 생성:
```javascript
// frontend/src/components/SettingsForm.jsx
'use client';

import { useForm } from 'react-hook-form';

export default function SettingsForm() {
  const { register, handleSubmit, formState: { errors } } = useForm();

  const onSubmit = (data) => {
    console.log(data);
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
      <input {...register('field', { required: true })} />
      {errors.field && <span>이 필드는 필수입니다</span>}
      <button type="submit">제출</button>
    </form>
  );
}
```

### 예제 3: Date-fns (로그 타임스탬프 포맷팅용)
```bash
/npm-setup date-fns "로그 타임스탬프 포맷 및 조작"
```

date-fns를 설치하고 유틸리티 생성:
```javascript
// frontend/src/lib/dateUtils.js
import { format, parseISO, formatDistance } from 'date-fns';

export function formatLogDate(dateString) {
  return format(parseISO(dateString), 'yyyy-MM-dd HH:mm:ss');
}

export function getRelativeTime(dateString) {
  return formatDistance(parseISO(dateString), new Date(), { addSuffix: true });
}
```

## 모범 사례

1. **설치 전 기존 의존성 확인**
   ```bash
   npm list [패키지명]
   ```

2. **패키지 크기 검토**로 번들 비대화 방지
   ```bash
   npm info [패키지명]
   ```

3. **안정성을 위해 특정 버전 설치**
   ```bash
   npm install [패키지명]@[버전]
   ```

4. **필요시 package.json 스크립트 업데이트**
   ```json
   {
     "scripts": {
       "dev": "next dev",
       "build": "next build",
       "start": "next start"
     }
   }
   ```

5. **peer dependencies 확인**
   ```bash
   npm info [패키지명] peerDependencies
   ```

## 설치 후 단계

1. 설치 확인
   ```bash
   npm list [패키지명]
   ```

2. 관련 파일에서 import 업데이트

3. 개발 모드에서 테스트
   ```bash
   npm run dev
   ```

4. 콘솔 경고/에러 확인

## 일반적인 문제 & 해결방법

### 문제: 모듈을 찾을 수 없음
**해결방법**: Next.js 개발 서버 재시작
```bash
npm run dev
```

### 문제: 버전 충돌
**해결방법**: peer dependencies 확인 및 업데이트
```bash
npm install --legacy-peer-deps
```

### 문제: TypeScript 에러 (TS 사용 시)
**해결방법**: 타입 정의 설치
```bash
npm install --save-dev @types/[패키지명]
```

## 참고사항

- 항상 `frontend/` 디렉토리에서 `npm install` 실행
- 모든 패키지의 Next.js 호환성 확인
- TypeScript 지원이 좋은 패키지 선호
- 프로덕션을 위한 번들 크기 영향 고려
- 프로덕션에서 일관된 빌드를 위해 `npm ci` 사용
- `package-lock.json`을 버전 관리에 포함

## 유용한 NPM 명령어

```bash
# 설치된 패키지 목록
npm list --depth=0

# 오래된 패키지 확인
npm outdated

# 특정 패키지 업데이트
npm update [패키지명]

# 패키지 제거
npm uninstall [패키지명]

# 클린 설치 (node_modules 새로 설치)
npm ci
```
