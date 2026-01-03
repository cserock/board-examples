"""
초기 데이터 삽입 스크립트
사용법: python manage.py shell < initial_data.py
또는: python manage.py shell
     >>> exec(open('initial_data.py').read())
"""

from posts.models import Post
from django.utils import timezone

# 기존 데이터가 있으면 스킵
if Post.objects.count() == 0:
    posts_data = [
        {
            'title': 'Django 게시판 프로젝트 시작하기',
            'content': '''Django를 사용하여 게시판 애플리케이션을 만들어보겠습니다.

이 프로젝트는 다음과 같은 기능을 포함합니다:
- 게시글 목록 보기
- 게시글 작성
- 게시글 상세 보기
- 게시글 수정
- 게시글 삭제

Bootstrap 5를 사용하여 반응형 디자인을 적용했습니다.'''
        },
        {
            'title': 'Bootstrap 5 스타일링 가이드',
            'content': '''Bootstrap 5를 사용하여 아름다운 UI를 구현하는 방법을 알아봅시다.

주요 컴포넌트:
- 카드(Card): 게시글을 표시하는 데 사용
- 테이블(Table): 목록을 표시하는 데 사용
- 버튼(Button): 액션을 수행하는 데 사용
- 폼(Form): 데이터 입력에 사용

반응형 디자인을 위해 컨테이너와 그리드 시스템을 활용합니다.'''
        },
        {
            'title': 'CRUD 기능 구현하기',
            'content': '''Django의 클래스 기반 뷰를 사용하여 CRUD 기능을 구현했습니다.

사용된 뷰:
- ListView: 게시글 목록
- DetailView: 게시글 상세
- CreateView: 게시글 작성
- UpdateView: 게시글 수정
- DeleteView: 게시글 삭제

각 뷰는 적절한 템플릿과 연결되어 있으며, 성공 메시지를 표시합니다.'''
        },
        {
            'title': 'Django 모델과 마이그레이션',
            'content': '''Django의 모델 시스템을 사용하여 데이터베이스 스키마를 정의합니다.

Post 모델:
- id: 자동 증가 기본 키
- title: 제목 (CharField, max_length=200)
- content: 내용 (TextField)
- created_at: 작성일시 (DateTimeField, auto_now_add=True)

마이그레이션을 통해 데이터베이스 테이블을 생성하고 관리합니다.'''
        },
        {
            'title': '프로젝트 완성 및 배포',
            'content': '''프로젝트가 완성되었습니다!

다음 단계:
1. python manage.py makemigrations
2. python manage.py migrate
3. python manage.py createsuperuser
4. python manage.py runserver

http://127.0.0.1:8000/posts/ 에서 게시판을 확인할 수 있습니다.

추가로 구현할 수 있는 기능:
- 댓글 시스템
- 파일 업로드
- 검색 기능
- 페이지네이션 개선
- 사용자 인증'''
        }
    ]

    for post_data in posts_data:
        Post.objects.create(**post_data)
    
    print(f'성공적으로 {len(posts_data)}개의 게시글을 생성했습니다!')
else:
    print('이미 데이터가 존재합니다. 스킵합니다.')

