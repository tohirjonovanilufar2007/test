from django.shortcuts import render, redirect
from django.db.models import Q

from .models import *
from django.contrib import messages
from .forms import ProjecForm

# & |
from django.core.paginator import Paginator
def projects_page(request, page_number=1):
    text = ''
    if request.GET.get('text'):
        text = request.GET.get('text')
    projects = Project.objects.filter(
        Q(title__icontains=text) |
        Q(owner__username__icontains=text)
    )
    paginator = Paginator(projects, 3)
    if page_number:
        page_obj = paginator.page(int(page_number))
    else:
        page_obj = paginator.page(1)
    context = {
        "projects": page_obj,
    }
    return render(request, 'projects.html', context)


def single_project(request, project_id):
    project = Project.objects.get(id=project_id)
    user = request.user.profile
    try:
        review = Review.objects.get(owner=user, project=project)
        messages.error(request, 'comment yozilgan')
    except:
        if request.method == 'POST':
            commentary = request.POST.get('commentariy')
            review = Review.objects.create(
                owner=request.user.profile,
                project=project,
                comment=commentary
            )
            review.save()
            messages.success(request, 'comment yozildi')

    context = {
        'project': project
    }
    return render(request, 'single-project.html', context)


def create_project(request):
    form = ProjecForm()
    if request.method == 'POST':
        form = ProjecForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user.profile
            project.save()
            return redirect('projects_page')
    context = {
        'form': form
    }
    return render(request, 'project-form.html', context)
git
def update_project(request, project_id):
    project = Project.objects.get(id=project_id)
    form = ProjecForm(instance=project)
    if request.method == 'POST':
        form = ProjecForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user.profile
            project.save()
            return redirect('projects_page')
    context = {
        'form': form
    }
    return render(request, 'project-form.html', context)

