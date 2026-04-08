from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('import/', views.import_students, name='import_students'),
    path('report/', views.student_report, name='student_report'),
]