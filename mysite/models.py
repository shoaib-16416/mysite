from django.db import models
from django.utils import timezone
import datetime
from datetime import timedelta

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
    
class Book(models.Model):
    name = models.CharField(max_length=200)
    was_published = models.IntegerField()
    latest_version = models.FloatField()
    
    def __str__(self):
        return self.name
    