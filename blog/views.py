from django.shortcuts import render, get_object_or_404
from django.shortcuts import render,redirect
from blog.models import Category,Blog
from django.http import HttpResponse
# Create your views here.

# funct posts by category 

def posts_by_category(request, category_id ):
    print(category_id)
    posts=Blog.objects.filter(category=category_id, status="published")
    # try:
    #  category=Category.objects.get(id=category_id)
    category= get_object_or_404(Category, id=category_id)
    # except Category.DoesNotExist:
    #      return redirect("home")
    context={
        'posts':posts,
        'category_id':category_id,
        'category':category
    }
    print(posts)
    return render(request, "posts_by_category.html", context)