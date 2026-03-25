from django.contrib import admin
from .models import Post, Feedback


class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'content', 'created_by', 'created_at']


class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at']


admin.site.register(Post, PostAdmin)   # ✅ faqat shu bo‘lsin
admin.site.register(Feedback, FeedbackAdmin)
