from django.urls import path
from .views import *

urlpatterns = [
    path('', projects_page, name='projects_page'),
    path('<int:page_number>/', projects_page, name='projects_paginator'),

    path('project/<str:project_id>/', single_project, name="single_project"),
    path('create-project/', create_project, name='create_project'),
    path('update-project/<str:project_id>/', update_project, name='update_project'),
]