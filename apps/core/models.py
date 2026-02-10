from django.db import models

# Create your models here.

class Submission(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    transcript = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)