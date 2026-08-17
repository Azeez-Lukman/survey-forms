from django.urls import path
from . import views

app_name = 'form'

urlpatterns = [
    path('', views.survey_create, name='survey_create'),
    path('responses/', views.survey_list, name='survey_list'),
]


