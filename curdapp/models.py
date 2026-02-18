from django.db import models

# Create your models here.

class add_notes(models.Model):
    title=models.TextField(max_length=100)
    content=models.TextField()

    def __str__(self):
         return self.title
