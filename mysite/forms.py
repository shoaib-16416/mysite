from django import forms
from .models import Book

class BookForm(forms.Form):
    class Meta:
        model = Book
        fields = ['name','was_published','latest_version']
        
        
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)
    
    def send_email(self):
        # send email using the self.cleaned_data dictionary
        pass