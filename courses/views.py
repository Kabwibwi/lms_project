from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Enrollment
from django.contrib.auth.decorators import login_required
from reportlab.pdfgen import canvas
from django.http import HttpResponse

def course_list(request):
    courses = Course.objects.filter(is_active=True)
    return render(request, "courses/course_list.html", {"courses": courses})

@login_required
def enroll(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    return redirect("my_courses")

@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(student=request.user)
    return render(request, "courses/my_courses.html", {"enrollments": enrollments})

@login_required
def certificate(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id, student=request.user)
    if not enrollment.completed:
        return HttpResponse("You must complete the course before accessing the certificate.")

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="certificate.pdf"'
    p = canvas.Canvas(response)
    p.setFont("Helvetica-Bold", 20)
    p.drawString(100, 750, "Certificate of Completion")
    p.setFont("Helvetica", 14)
    p.drawString(100, 700, f"This certifies that {request.user.username}")
    p.drawString(100, 670, f"has successfully completed {enrollment.course.title}.")
    p.showPage()
    p.save()
    return response
