# from django.shortcuts import render

# # Create your views here.
# from django.shortcuts import render

# def home(request):
#     return render(request, "blog/index.html")

from django.shortcuts import render, get_object_or_404
from .models import Post

def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, "blog/index.html", {"posts": posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "blog/detail.html", {"post": post})