from django.db import models
import uuid
from users.models import *

class Project(models.Model):
    owner = models.ForeignKey(Profile, on_delete=models.SET_NULL, blank=True, null=True)

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='project_images/', blank=True, null=True, default='defalut.jpg')
    tags = models.ManyToManyField('Tags', blank=True, null=True)

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    source_link = models.TextField(blank=True, null=True)
    id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True, primary_key=True)

    vote_total = models.IntegerField(default=0, blank=True, null=True)
    vote_ratio = models.IntegerField(default=0, blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Loyiha'
        verbose_name_plural = 'Loyihalar'

        ordering = ['-vote_total', '-vote_ratio', 'title']


class Tags(models.Model):
    name= models.CharField(max_length=200)
    id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True, primary_key=True)

    def __str__(self):
        return self.name

class Review(models.Model):
    VOTE_TYPE = (
        ('like', 'Like'),
        ('dislike', 'Dislike')
    )

    owner = models.ForeignKey(Profile, on_delete=models.CASCADE, null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    comment = models.TextField(blank=True, null=True)
    vote = models.CharField(max_length=200, choices=VOTE_TYPE, blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True, primary_key=True)

    class Meta:
        unique_together =[['owner', 'project']]

    def __str__(self):
        return self.comment

