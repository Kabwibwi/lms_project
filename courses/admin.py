from django.contrib import admin
from .models import Course, Enrollment

admin.site.register(Course)
admin.site.register(Enrollment)



admin.site.site_header = "LMS Administration"
admin.site.site_title = "LMS Admin Portal"
admin.site.index_title = "Welcome to FRUTREP Computer Program"

