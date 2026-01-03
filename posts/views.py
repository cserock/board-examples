from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
import requests
import json
from .models import Post
from .forms import PostForm


class PostListView(ListView):
    model = Post
    template_name = 'posts/list.html'
    context_object_name = 'posts'
    paginate_by = 10


class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/detail.html'
    context_object_name = 'post'


class PostCreateView(SuccessMessageMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/form.html'
    success_url = reverse_lazy('posts:list')
    success_message = '게시글이 성공적으로 작성되었습니다.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = '게시글 작성'
        context['submit_button'] = '작성하기'
        return context


class PostUpdateView(SuccessMessageMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/form.html'
    success_url = reverse_lazy('posts:list')
    success_message = '게시글이 성공적으로 수정되었습니다.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = '게시글 수정'
        context['submit_button'] = '수정하기'
        return context


class PostDeleteView(DeleteView):
    model = Post
    template_name = 'posts/delete_confirm.html'
    success_url = reverse_lazy('posts:list')
    success_message = '게시글이 성공적으로 삭제되었습니다.'

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, self.success_message)
        return super().delete(request, *args, **kwargs)


@require_http_methods(["GET", "POST"])
def sentiment_analysis_view(request):
    """
    감성분석 뷰
    GET: 입력 폼 표시
    POST: API 호출하여 결과 표시
    """
    result = None
    error_message = None
    sentence = ""
    
    if request.method == 'POST':
        sentence = request.POST.get('sentence', '').strip()
        
        if not sentence:
            error_message = "문장을 입력해주세요."
        else:
            try:
                # API 호출
                api_url = "http://localhost:8088/classification/sentiment"
                headers = {
                    "Authorization": "Bearer 05ac3793-8a82-4e5e-9e24-b084a77042b7",
                    "Content-Type": "application/json"
                }
                payload = {
                    "sentence": sentence
                }
                
                response = requests.post(api_url, headers=headers, json=payload, timeout=10)
                response.raise_for_status()
                
                result = response.json()
                
                # 확률을 퍼센트로 변환하고 정렬
                if isinstance(result, list):
                    for item in result:
                        if 'prob' in item:
                            item['prob_percent'] = round(item['prob'] * 100, 2)
                    # 확률 내림차순 정렬
                    result = sorted(result, key=lambda x: x.get('prob', 0), reverse=True)
                
            except requests.exceptions.RequestException as e:
                error_message = f"API 호출 중 오류가 발생했습니다: {str(e)}"
            except json.JSONDecodeError:
                error_message = "API 응답을 파싱하는 중 오류가 발생했습니다."
            except Exception as e:
                error_message = f"예상치 못한 오류가 발생했습니다: {str(e)}"
    
    context = {
        'sentence': sentence,
        'result': result,
        'error_message': error_message,
    }
    
    return render(request, 'posts/sentiment_analysis.html', context)

