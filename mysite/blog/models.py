from django.db import models
class Post(models.Model):
    titlu = models.CharField(max_length=200)
    continut = models.TextField()
    data = models.DateTimeField(auto_now_add=True)