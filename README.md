# Django 게시판 프로젝트

Django와 Bootstrap 5를 사용한 간단한 게시판(CRUD) 웹 애플리케이션입니다.

## 프로젝트 구조

```
bulletin_board/
├── bulletin_board/          # 프로젝트 설정
│   ├── __init__.py
│   ├── settings.py          # Django 설정
│   ├── urls.py              # 프로젝트 URL 설정
│   ├── wsgi.py
│   └── asgi.py
├── posts/                   # 게시판 앱
│   ├── __init__.py
│   ├── models.py           # Post 모델
│   ├── views.py            # CRUD 뷰
│   ├── urls.py             # 앱 URL 설정
│   ├── forms.py            # PostForm
│   └── admin.py            # 관리자 설정
├── templates/              # 템플릿 파일
│   ├── base.html           # 기본 템플릿
│   └── posts/
│       ├── list.html       # 목록 페이지
│       ├── detail.html     # 상세 페이지
│       ├── form.html       # 작성/수정 폼
│       └── delete_confirm.html  # 삭제 확인
├── static/                 # 정적 파일
├── manage.py
├── requirements.txt
├── initial_data.py         # 초기 데이터 스크립트
└── README.md
```

## 설치 및 실행 방법

### 1. 가상환경 생성 및 활성화 (선택사항)

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 데이터베이스 마이그레이션

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. 관리자 계정 생성

```bash
python manage.py createsuperuser
```

### 5. 초기 데이터 삽입 (선택사항)

```bash
python manage.py shell < initial_data.py
```

또는 Django shell에서:

```bash
python manage.py shell
>>> exec(open('initial_data.py').read())
```

### 6. 개발 서버 실행

```bash
python manage.py runserver
```

브라우저에서 `http://127.0.0.1:8000/posts/` 접속

## 주요 기능

### CRUD 기능

- **목록 (List)**: `/posts/` - 게시글 목록 보기 (최신순 정렬)
- **작성 (Create)**: `/posts/new/` - 새 게시글 작성
- **상세 (Read)**: `/posts/<id>/` - 게시글 상세 보기
- **수정 (Update)**: `/posts/<id>/edit/` - 게시글 수정
- **삭제 (Delete)**: `/posts/<id>/delete/` - 게시글 삭제 (확인 메시지 포함)

### 모델

- **Post**: 게시글 모델
  - `id`: 자동 증가 기본 키
  - `title`: 제목 (CharField, max_length=200)
  - `content`: 내용 (TextField)
  - `created_at`: 작성일시 (DateTimeField, auto_now_add=True)

### UI/UX

- Bootstrap 5 CDN 사용
- 반응형 디자인
- Bootstrap Icons 사용
- 메시지 알림 시스템
- 모달을 사용한 삭제 확인

## 기술 스택

- **Backend**: Django 5.1
- **Frontend**: Bootstrap 5.3.2
- **Database**: SQLite (기본)
- **Icons**: Bootstrap Icons

## 파일 설명

### models.py
Post 모델 정의 및 메타데이터 설정

### views.py
클래스 기반 뷰를 사용한 CRUD 구현:
- `PostListView`: 목록 보기
- `PostDetailView`: 상세 보기
- `PostCreateView`: 작성
- `PostUpdateView`: 수정
- `PostDeleteView`: 삭제

### forms.py
PostForm (ModelForm) 정의 및 위젯 스타일링

### urls.py
URL 라우팅 설정 (네임스페이스: `posts`)

### admin.py
Django 관리자 페이지에 Post 모델 등록

## 추가 개발 가능한 기능

- 사용자 인증 및 권한 관리
- 댓글 시스템
- 파일 업로드 기능
- 검색 기능
- 태그/카테고리 기능
- 좋아요/조회수 기능
- 페이지네이션 개선

## 라이선스

이 프로젝트는 교육 목적으로 제작되었습니다.

