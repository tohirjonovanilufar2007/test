from django.contrib import admin
from .models import *


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'vote_ratio', 'vote_total', 'owner']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['owner', 'project', 'comment', 'vote']


@admin.register(Tags)
class TagsAdmin(admin.ModelAdmin):
    list_display = ['name']

