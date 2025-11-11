from django.urls import path
from django.views.generic import TemplateView
from django.views.generic import ListView
from . import views
my_app = 'mysite'
urlpatterns = [
    path('',views.IndexView.as_view(), name='index'),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path('<int:question_id>/vote/', views.vote, name='vote'),
    path("<int:pk>/result/",views.ResultView.as_view(),name="result"),
    path('about/',TemplateView.as_view(template_name='mysite/about.html')),
    path('book/', views.BookViews.as_view(), name="book"),
    path('views/', views.Views.as_view(), name='book'),
    path('publisher/', views.PublisherListView.as_view(), name = 'publisher'),
    path("books/<publisher>/", views.PublisherBookListView.as_view()),
    path("authors/<int:pk>/", views.AuthorDetailView.as_view(), name="author-detail"),
    path("author/add/", views.AuthorCreateView.as_view(), name="author-add"),
    path("author/<int:pk>/", views.AuthorUpdateView.as_view(), name="author-update"),
    path("author/<int:pk>/delete/", views.AuthorDeleteView.as_view(), name="author-delete"),
    path("author/<int:pk>/interest/",views.RecordInterestView.as_view(),name="author-interest",),
    path("publisher_detail/<int:pk>/", views.PublisherDetailView.as_view(), name="publisher_detiail"),
]
