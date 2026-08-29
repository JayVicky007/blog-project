from django.contrib import admin
from .models import Blog, Contact, Comment, Category

admin.site.register(Blog)
admin.site.register(Contact)
admin.site.register(Comment)
admin.site.register(Category)
