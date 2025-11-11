from django.shortcuts import render,get_object_or_404
from mysite.models import Question,Choice,Book,Publisher,Author
from django import forms
from django.views.generic.edit import FormMixin
from django.http import HttpResponse,Http404,HttpResponseRedirect
from django.urls import reverse
from django.views import generic,View
from mysite.forms import BookForm,ContactForm
from django.views.generic import ListView
from datetime import timezone
from django.urls import reverse_lazy
from django.views.generic.detail import SingleObjectMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse,HttpResponseForbidden, HttpResponseRedirect
from django.views.generic.edit import FormView,CreateView,UpdateView,DeleteView
import asyncio
# Create your views here.
# def index(request):
#     latest_question = Question.objects.all().order_by('publication_date')[:2]
#     output = " ,".join([q.question_text for q in latest_question])
#     return HttpResponse(output)

# def detail(request, question_id):
#     try:
#         question = Question.objects.get(pk=question_id)
#     except Question.DoesNotExist:
#         raise Http404('404 does not exist.')
#     return HttpResponse('you are looking at django tutorial %s.' %question_id)

# def result(request, question_id):
#     response = 'Are you looking for question %s'
#     return HttpResponse(response%question_id)


# def vote(request,question_id):
#     question = get_object_or_404(Question, pk=question_id)
#     try:
#         selected_choice = question.choice_set.get(pk=request.POST["choice"])
#     except (KeyError,Choice.DoesNotExist):
#         return render(request, 'mysite/detail.html', {'question':question,'error_message':'You did not select a choice.'})
    
#     else:
#         selected_choice.vote += 1
#         selected_choice.save()
#     return HttpResponseRedirect(reverse('mysite:result', args=(question.id,)))

# def result(request,pk):
#     question = get_object_or_404(Question, pk = pk)
#     return render(request, 'mysite/result.html',{'question':question, 'error_message':'is not selected yet.'})
#GENERIC CLASS_BASED_VIEWS
class IndexView(generic.ListView):
    template_name ='mysite/index.html'
    context_object_name = 'latest_question_list'
    
    def get_queryset(self):
        """return last five published questions"""
        return Question.objects.order_by("-publication_date")[:5]
    
class DetailView(generic.DetailView):
    model = Question
    template_name = 'mysite/detail.html'
    
class ResultView(generic.DetailView):
    model = Question
    template_name = 'mysite/result.html'
    
def  vote(request,question_id):
   question = get_object_or_404(Question, pk=question_id)
   return render(request, 'mysite/vote.html', {'question': question})    
    
    
class AboutView(generic.DetailView):
    template_name = 'mysite/about.html'
    
class BookViews(generic.ListView
                ):
    model = Book
    def head(self, *args, **kwargs):
        latest_version = self.get_queryset().latest("was_published")
        response = HttpResponse(
            # RFC 1123 date format.
            headers={
                "Last-Modified": latest_version.was_published.strftime(
                    "%a, %d %b %Y %H:%M:%S GMT"
                )
            },
        )
        return response
    
class AsyncView(generic.View):
    async def get(self, request, *args, **kwargs):
        # Perform io-blocking view logic using await, sleep for example.
        await asyncio.sleep(1)
        return HttpResponse("Hello async world!")
    
#FUNCTION_BASED VIEWS

# def view(request):
#     if request.method == "POST":
#         form = BookForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return HttpResponseRedirect('/book/')
#         else:
#             form = BookForm(initial={"key": "value"})

#     return render(request, "form_template.html", {"form": form})

class Views(View):
    form_class = BookForm
    initial = {"name": "", "was_published": 2025, "latest_version": 1.0}
    template_name = "mysite/book_form.html"

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        return render(request, self.template_name, {"form": form})

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            # <process form cleaned data>
            return HttpResponseRedirect("/book/")

        return render(request, self.template_name, {"form": form})    
 #CLASS_BASED VIEWS   
class PublisherListView(ListView):
    model = Publisher
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get a context
        context = super().get_context_data(**kwargs)
        # Add in a QuerySet of all the books
        context["book_list"] = Book.objects.all()
        return context
    
    
class PublisherDetailView(generic.DetailView):
    model = Publisher
    queryset = Publisher.objects.all()
    
    
class BooklistView(ListView):
    queryset = Book.objects.order_by('-publication_date')
    context_object_name = 'book_list'
    
    
class PublisherBookListView(ListView):
    template_name = "books/books_by_publisher.html"

    def get_queryset(self):
        self.publisher = get_object_or_404(Publisher, name=self.kwargs["publisher"])
        return Book.objects.filter(publisher=self.publisher)
    
class AuthorDetailView(DetailView):
    queryset = Author.objects.all()

    def get_object(self):
        obj = super().get_object()
        # Record the last accessed date
        obj.last_accessed = timezone.now()
        obj.save()
        return obj
 #FORM_HANDLING VIEWS IN DGANGO   
class ContactFormView(FormView):
    template_name = 'mysite/contact.html'
    form_class = ContactForm
    success_url = '/thanks/'
    
    def form_valid(self,form):
        # this form data when valid form has been posted
        #It should return an HttpResponse
        form.send_email()
        return super().form_valid(form)


class JsonableResponseMixin:
    """
    Mixin to add JSON support to a form.
    Must be used with an object-based FormView (e.g. CreateView)
    """

    def form_invalid(self, form):
        response = super().form_invalid(form)
        if self.request.accepts("text/html"):
            return response
        else:
            return JsonResponse(form.errors, status=400)

    def form_valid(self, form):
        # We make sure to call the parent's form_valid() method because
        # it might do some processing (in the case of CreateView, it will
        # call form.save() for example).
        response = super().form_valid(form)
        if self.request.accepts("text/html"):
            return response
        else:
            data = {
                "pk": self.object.pk,
            }
            return JsonResponse(data)



class AuthorCreateView(LoginRequiredMixin, CreateView):
    model = Author
    fields = ["name"]

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)



class AuthorUpdateView(UpdateView):
    model = Author
    fields = ["name"]


class AuthorDeleteView(DeleteView):
    model = Author
    success_url = reverse_lazy("author-list")


class RecordInterestView(SingleObjectMixin, View):
    """Records the current user's interest in an author."""

    model = Author

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden()

        # Look up the author we're interested in.
        self.object = self.get_object()
        # Actually record interest somehow here!

        return HttpResponseRedirect(
            reverse("author-detail", kwargs={"pk": self.object.pk})
        )
        

class PublisherDetailView(SingleObjectMixin, ListView):
    paginate_by = 2
    template_name = "mysite/publisher_detail.html"

    def get(self, request, *args, **kwargs):
        self.object = self.get_object(queryset=Publisher.objects.all())
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["publisher"] = self.object
        return context

    def get_queryset(self):
        return self.object.book_set.all()
    

class AuthorInterestForm(forms.Form):
    message = forms.CharField()


class AuthorDetailView(FormMixin, DetailView):
    model = Author
    form_class = AuthorInterestForm

    def get_success_url(self):
        return reverse("author-detail", kwargs={"pk": self.object.pk})

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden()
        self.object = self.get_object()
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)

    def form_valid(self, form):
        # Here, we would record the user's interest using the message
        # passed in form.cleaned_data['message']
        return super().form_valid(form)