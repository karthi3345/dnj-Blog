from django.shortcuts import render
from django.http import HttpResponse
from blog.models import Category,Blog



def home(request):
    categories=Category.objects.all()
    featured_post=Blog.objects.filter(is_featured=True, status="published").order_by("updated_at")[:3]
    # print(categories)
    # print(featured_post)
    posts = Blog.objects.filter(is_featured=False, status="published")
    print(posts)
    
    
    
    context={
        'categories':categories,
        'featured_post':featured_post,
        'posts':posts,
    }
    return render(request,"home.html",context)