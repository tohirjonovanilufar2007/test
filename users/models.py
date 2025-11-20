from django.db import models
import uuid
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    username = models.CharField(max_length=100, verbose_name='Foydalanuvchi nomi')
    location = models.CharField(max_length=200, verbose_name='Joylashuvi', blank=True, null=True)
    email = models.EmailField(max_length=200, verbose_name='Email pochta')
    short_intro = models.TextField(verbose_name='ozi haqida qisqacha', blank=True, null=True)
    bio = models.TextField(verbose_name='Ozi haqida', blank=True, null=True)
    social_github = models.CharField(max_length=200, blank=True, null=True, verbose_name='Github')
    social_telegram = models.CharField(max_length=200, blank=True, null=True, verbose_name='telegram')
    social_instagram = models.CharField(max_length=200, blank=True, null=True, verbose_name='instagram')
    social_linkedin = models.CharField(max_length=200, blank=True, null=True, verbose_name='linkedin')
    social_facebook = models.CharField(max_length=200, blank=True, null=True, verbose_name='facebook')

    image = models.ImageField(upload_to='profiles/', null=True, blank=True)

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    id = models.UUIDField(default=uuid.uuid4, editable=False,
                          primary_key=True, unique=True)

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "Profil"
        verbose_name_plural = "Profillar"

class Skills(models.Model):
    owner = models.ForeignKey(Profile, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    id = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True, editable=False)

    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Ko'nikma"
        verbose_name_plural = "Ko'nikmalar"


class Inbox(models.Model):
    sender = models.ForeignKey(Profile, on_delete=models.SET_NULL, blank=True, null=True, related_name='sent_messages')
    recipient = models.ForeignKey(Profile, on_delete=models.SET_NULL, blank=True, null=True, related_name='received_messages')
    name = models.CharField(max_length=200, blank=True, null=True)
    text = models.TextField()
    email = models.EmailField(max_length=200, blank=True, null=True)
    is_read = models.BooleanField(default=False, blank=True, null=True)

    created = models.DateTimeField(auto_now_add=True, blank=True, null=True)

    def __str__(self):
        return self.name


