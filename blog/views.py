from django.shortcuts import render, reverse, redirect
from django.http.response import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods, require_POST, require_GET
from .models import BlogCategory, Blog, BlogComment
from .forms import PublishForm
from django.db.models import Q
def index(request):
    # 获取所有博客，按发布时间倒序排列
    blogs = Blog.objects.all().order_by('-create_time')
    return render(request, 'index.html', {'blogs': blogs})

def blog_detail(request, blog_id):
    blog = Blog.objects.get(pk=blog_id)
    return render(request, 'blog_detail.html', context={'blog': blog})

@require_http_methods(["GET", "POST"])
@login_required()
def pub_blog(request):
    if request.method == 'GET':
        categories = BlogCategory.objects.all()
        return render(request, 'pub_blog.html', {'categories': categories})
    else:
        form = PublishForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data.get('title')
            category_id = form.cleaned_data.get('category')
            content = form.cleaned_data.get('content')
            blog = Blog.objects.create(title=title, content=content, category_id=category_id, author=request.user)
            return JsonResponse({'code': 200, 'msg': '发布成功', 'data': {'blog_id': blog.id}})
        else:
            return JsonResponse({'code': 400, 'msg': '发布失败', 'data': form.errors})

@require_POST
@login_required
def pub_comment(request, blog_id):
    blog = Blog.objects.get(pk=blog_id)
    content = request.POST.get('content')
    # 简单判断内容不能为空
    if not content:
        return JsonResponse({"code": 400, "msg": "评论不能为空"})
    # 创建评论
    BlogComment.objects.create(
        blog=blog,
        content=content,
        author=request.user
    )
    return JsonResponse({"code": 200, "msg": "评论成功"})

@require_GET
def search(request):
    keyword = request.GET.get('keyword')
    blogs = Blog.objects.filter(Q(title__icontains=keyword) | Q(content__icontains=keyword))
    return render(request, 'index.html', {'blogs': blogs})
