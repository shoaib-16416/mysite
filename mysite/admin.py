from django.contrib import admin
from .models import Question,Choice,Book,Author,Publisher
# Register your models here.
@admin.register(Question)
class Questionadmin(admin.ModelAdmin):
    list_display = ['question_text','publication_date']

@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ['question','choice_text','vote']
    
    
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by']
# class AuthorAdmin(admin.ModelAdmin):
#     list_display = ['name', 'email', 'salutation', 'headshot']


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'country', 'website']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'publisher', 'publication_date']

    # def get_authors(self, obj):
    #     return ", ".join([a.name for a in obj.author.all()])  # note lowercase field name
    # get_authors.short_description = 'Authors'