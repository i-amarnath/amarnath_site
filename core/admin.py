# core/admin.py
from django.contrib import admin
from .models import Post, Venture, Experience

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "published", "created_at")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Venture)
class VentureAdmin(admin.ModelAdmin):
    list_display = ("name",)

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "is_current", "start_date")

