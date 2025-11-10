from django.contrib import admin
from .models import Question,Choice,Book
# Register your models here.
@admin.register(Question)
class Questionadmin(admin.ModelAdmin):
    list_display = ['question_text','publication_date']

@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ['question','choice_text','vote']
    
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['name','was_published','latest_version']