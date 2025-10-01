from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('enroll/<int:course_id>/', views.enroll, name='enroll'),
    path('my-courses/', views.my_courses, name='my_courses'),
    path('certificate/<int:enrollment_id>/', views.certificate, name='certificate'),
]
