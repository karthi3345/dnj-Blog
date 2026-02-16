from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    category_name=models.CharField(max_length=100, unique=True)
    # if it is sports irutha one category 
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    
    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
    
    
    def __str__(self):
        return self.category_name
    
    

class Blog(models.Model):
    
    STATUS_CHOICES = (
    ('draft', 'Draft'),
    ('published', 'Published'),
)

    title=models.CharField(max_length=100)
    slug=models.SlugField(max_length=200, unique=True, blank=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    featured_image=models.ImageField(upload_to='uplaods/%y/%m/%d')
    short_description=models.TextField(max_length=500)
    blog_body=models.TextField(max_length=2000)
    status = models.CharField(
        choices=STATUS_CHOICES,
        default='draft',
    )
    
    is_featured=models.BooleanField(db_default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    

       
       
    def __str__(self):
        return self.title