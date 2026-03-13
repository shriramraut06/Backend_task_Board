from django.db import models

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]

    title = models.CharField(max_length=255)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    estimated_time = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)
    locked_until = models.DateTimeField(null=True, blank=True)

class Category(models.Model):
    pass   #rest of fields

class Tag(models.Model):
    pass  #rest of fields

class post(models.Model):
    title = models.CharField(max_length=250)
    content = models.TextField()
    categories = models.ManyToManyField(Category, related_name='posts',blank=True)
    tags  = models.ManyToManyField(Tag, related_name='posts', blank=True)


class Blog(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextChoices(blank=True)
    posts = models.ManyToManyField('post', related_name='blogs', blank=True)
    created__at = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

   