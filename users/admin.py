from django.contrib import admin

from .models import *

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['id', 'username']


@admin.register(Skills)
class SkillsAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'owner']


@admin.register(Inbox)
class InboxAdmin(admin.ModelAdmin):
    list_display = ['sender', 'recipient', 'name']

