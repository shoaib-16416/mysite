from django.db import models
from django.utils import timezone
from django.urls import reverse
import datetime
from datetime import timedelta
from django.contrib.auth.models import User

# Create your models here.
class Question(models.Model):
    question_text = models.CharField(max_length=100)
    publication_date = models.DateTimeField('publication date')
    
    
    def __str__(self):
        return self.question_text
    
    
    def was_published_recently(self):
        return self.publication_date >= timezone.now() - datetime.timedelta(days=1)
    
    
class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=100)
    vote= models.IntegerField(default=0)
    
    def __str__(self):
        return self.choice_text
    

class Publisher(models.Model):
    name = models.CharField(max_length=100)
    address  = models.CharField(max_length=200)
    city = models.CharField(max_length=50)
    state_province = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    website = models.URLField()
    
    class Meta:
        ordering = ['-name']
    
    def __str__(self):
        return self.name
    
    
# class Author(models.Model):
#     salutation = models.CharField(max_length=20)
#     name = models.CharField(max_length=50)
#     email = models.EmailField()
#     headshot = models.ImageField(upload_to='Authors_headshots')
    
#     def get_absolute_url(self):
#         return reverse("author-detail", kwargs={"pk": self.pk})
    
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ManyToManyField('Author')
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    publication_date = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return self.name
    
class Author(models.Model):
    name = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
