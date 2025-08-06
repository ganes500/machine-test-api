from django.urls import path
from . import views
urlpatterns = [
path('clients/', views.ClientListCreateAPIView.as_view()),
path('clients/<int:pk>/', views.ClientRetrieveUpdateDestroyAPIView.as_view()),
path('clients/<int:pk>/projects/', views.ProjectCreateAPIView.as_view()),
path('projects/', views.ProjectListByUserAPIView.as_view()),
]