# API Integration Skill

FastAPI 백엔드 엔드포인트와 Next.js 프론트엔드를 통합하여 API 라우트와 클라이언트 fetch 함수를 모두 생성합니다.

## 사용법

```bash
/api-integration [엔드포인트명] [메소드] [설명]
```

## 매개변수

- `엔드포인트명`: API 엔드포인트 경로 (예: logs, users/login)
- `메소드`: HTTP 메소드 (GET, POST, PUT, DELETE)
- `설명`: 엔드포인트의 기능에 대한 간단한 설명

## 이 스킬이 하는 일

1. `backend/app/api/`에 FastAPI 라우트 생성
2. `backend/app/schemas/`에 Pydantic 스키마 생성
3. `frontend/src/lib/api.js`에 API 클라이언트 함수 추가
4. 적절한 에러 처리 및 타입 검증 보장
5. RESTful 규칙 준수
6. 예제 요청/응답 문서 포함

## 백엔드 API 템플릿

### FastAPI 라우트 (`backend/app/api/[endpoint].py`)
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import ResponseSchema, RequestSchema
from app.core.database import get_db

router = APIRouter()

@router.get("/endpoint", response_model=ResponseSchema)
async def get_endpoint(db: Session = Depends(get_db)):
    """
    엔드포인트 설명
    """
    try:
        # 구현 내용
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### Pydantic 스키마 (`backend/app/schemas/[endpoint].py`)
```python
from pydantic import BaseModel
from typing import Optional, List

class RequestSchema(BaseModel):
    field1: str
    field2: Optional[int] = None

class ResponseSchema(BaseModel):
    status: str
    data: dict
```

## 프론트엔드 API 클라이언트 템플릿

### API 함수 (`frontend/src/lib/api.js`)
```javascript
// [엔드포인트 이름] API
export async function fetchEndpoint(params) {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/endpoint`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('엔드포인트 조회 오류:', error);
    throw error;
  }
}
```

## 모범 사례

- 일관된 명명 규칙 사용: Python은 snake_case, JavaScript는 camelCase
- 항상 에러 처리 포함
- 요청/응답 검증 추가
- 적절한 HTTP 상태 코드 사용
- docstring에 API 문서 포함
- RESTful URL 규칙 준수

## 예제

### 예제 1: GET 엔드포인트 생성
```bash
/api-integration logs GET "필터링이 가능한 방화벽 로그 조회"
```

다음을 생성:
- GET 라우트가 있는 `backend/app/api/logs.py`
- 응답 스키마가 있는 `backend/app/schemas/logs.py`
- `fetchLogs()` 함수가 추가된 `frontend/src/lib/api.js`

### 예제 2: POST 엔드포인트 생성
```bash
/api-integration users/login POST "사용자 인증 및 토큰 반환"
```

다음을 생성:
- POST /login 라우트가 있는 `backend/app/api/users.py`
- 로그인 요청/응답 스키마가 있는 `backend/app/schemas/users.py`
- `loginUser()` 함수가 추가된 `frontend/src/lib/api.js`

## API 구조

### 백엔드
```
backend/app/
├── api/
│   └── [endpoint].py
├── schemas/
│   └── [endpoint].py
└── main.py (라우터 등록)
```

### 프론트엔드
```
frontend/src/
└── lib/
    └── api.js (모든 API 함수)
```

## 환경 변수

백엔드 (`backend/.env`):
```
DATABASE_URL=sqlite:///./database/app.db
CORS_ORIGINS=http://localhost:3000
```

프론트엔드 (`frontend/.env.local`):
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 테스트

엔드포인트 생성 후:
1. 백엔드 테스트: `http://localhost:8000/docs` 방문
2. 프론트엔드 테스트: 컴포넌트에서 API 함수 사용
3. CORS 문제가 발생하면 CORS 설정 확인

## 참고사항

- 모든 엔드포인트는 `/api/v1/` 접두사 사용
- FastAPI는 `/docs`에서 OpenAPI 문서를 자동 생성
- 모든 데이터베이스 작업에 async/await 사용
- 프론트엔드 API 함수는 로딩 및 에러 상태를 처리해야 함
