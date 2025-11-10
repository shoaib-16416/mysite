from django.shortcuts import render,get_object_or_404
from mysite.models import Question,Choice,Book
from django.http import HttpResponse,Http404,HttpResponseRedirect
from django.urls import reverse
from django.views import generic,View
from mysite.forms import BookForm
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