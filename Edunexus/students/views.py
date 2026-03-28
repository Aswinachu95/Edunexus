from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import AchievementForm

from .models import (
    PlacementStatus,
    StudentProfile,
    Department,
    Course,
    PlacementOpportunity,
    JobApplication,
    Achievement,
    EventRegistration
)
from teachers.models import JobOpening, Event, Announcement
from alumni.models import CareerGuidance, AlumniJobPost

def student_register(request):

    departments = Department.objects.all()
    courses = Course.objects.all()

    if request.method == "POST":

        username = request.POST['username']
        register_number = request.POST['register_number']
        email = request.POST['email']
        phone_number = request.POST['phone_number']
        department_id = request.POST['department']
        course_id = request.POST['course']
        year = request.POST['year']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('students:student_register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('students:student_register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('students:student_register')

        if StudentProfile.objects.filter(register_number=register_number).exists():
            messages.error(request, "Register number already exists")
            return redirect('students:student_register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        StudentProfile.objects.create(
            user=user,
            register_number=register_number,
            department=Department.objects.get(id=department_id),
            course=Course.objects.get(id=course_id),
            year=year,
            phone_number=phone_number
        )

        messages.success(request, "Student registered successfully")
        return redirect('students:student_login')

    return render(request, 'students/student_register.html', {
        'departments': departments,
        'courses': courses
    })


def student_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('students:student_dashboard')
        else:
            messages.error(request, "Invalid login details")
            return redirect('students:student_login')

    return render(request, 'students/student_login.html')


def student_logout(request):
    logout(request)
    return redirect('students:student_login')


@login_required(login_url='students:student_login')
def student_dashboard(request):

    student = StudentProfile.objects.get(user=request.user)
    jobs = PlacementOpportunity.objects.all()
    applications = JobApplication.objects.filter(student=student)
    achievements = Achievement.objects.filter(student=request.user)
    placement_status = PlacementStatus.objects.filter(student=student).first()
    

    context = {
        'student': student,
        'jobs': jobs,
        'applications': applications,
        'achievements': achievements,
        'placement_status': placement_status,
    }

    return render(request, 'students/student_dashboard.html', context)

@login_required(login_url='students:student_login')
def job_list(request):

    teacher_jobs = JobOpening.objects.all()
    alumni_jobs = AlumniJobPost.objects.filter(status="Approved")
    context = {
        "teacher_jobs": teacher_jobs,
        "alumni_jobs": alumni_jobs
    }

    return render(
        request,
        "students/job_list.html",
        context
    )

@login_required
def apply_teacher_job(request, job_id):

    student = StudentProfile.objects.get(user=request.user)
    job = get_object_or_404(JobOpening, id=job_id)

    if JobApplication.objects.filter(student=student, job=job).exists():
        messages.error(request, "You already applied for this job")
        return redirect("students:job_list")

    JobApplication.objects.create(
        student=student,
        job=job
    )

    messages.success(request, "Application submitted successfully")

    return redirect("students:my_applications")

@login_required
def apply_alumni_job(request, job_id):

    student = StudentProfile.objects.get(user=request.user)
    alumni_job = get_object_or_404(AlumniJobPost, id=job_id)

    if JobApplication.objects.filter(student=student, alumni_job=alumni_job).exists():
        messages.error(request, "You already applied for this job")
        return redirect("students:job_list")

    JobApplication.objects.create(
        student=student,
        alumni_job=alumni_job
    )

    messages.success(request, "Application submitted successfully")

    return redirect("students:my_applications")

@login_required(login_url='students:student_login')
def view_events(request):

    events = Event.objects.all().order_by('-date')
    context = {
        'events': events
    }

    return render(request, 'students/events.html', context)

def view_announcements(request):

    announcements = Announcement.objects.all().order_by("-created_at")

    return render(
        request,
        "students/announcements.html",
        {"announcements": announcements}
    )

@login_required(login_url='students:student_login')
def my_applications(request):

    student = StudentProfile.objects.get(user=request.user)
    applications = JobApplication.objects.filter(student=student)

    return render(
        request,
        "students/my_applications.html",
        {"applications": applications}
    )


def career_guidance(request):

    posts = CareerGuidance.objects.select_related('alumni').order_by('-created_at')

    return render(
        request,
        "students/career_guidance.html",
        {"posts": posts}
    )

@login_required
def update_application_status(request, app_id):

    application = get_object_or_404(JobApplication, id=app_id)

    if application.job:
        company = application.job.company_name
        role = application.job.role
    else:
        company = application.alumni_job.company_name
        role = application.alumni_job.role

    if request.method == "POST":
        application.status = request.POST.get("status")
        application.save()
        return redirect('students:my_applications')

    return render(request, 'students/update_application_status.html', {
        'application': application,
        'company': company,
        'role': role
    })

def add_achievement(request):
    if request.method == 'POST':
        form = AchievementForm(request.POST, request.FILES)
        if form.is_valid():
            achievement = form.save(commit=False)
            achievement.student = request.user
            achievement.save()
            return redirect('students:student_dashboard')
    else:
        form = AchievementForm()

    return render(request, 'students/add_achievement.html', {'form': form})


@login_required(login_url='students:student_login')
def apply_event(request, event_id):

    event = get_object_or_404(Event, id=event_id)
    student = StudentProfile.objects.get(user=request.user)

    if request.method == "POST":

        EventRegistration.objects.create(
            event=event,
            student=student,
            event_name=event.title,
            student_name=request.user.username,
            department=student.department.name,
            course=student.course.name
        )

        messages.success(request, "Registered successfully for event")
        return redirect('students:view_events')

    return render(request, 'students/apply_event.html', {'event': event})

@login_required(login_url='students:student_login')
def my_achievements(request):

    achievements = Achievement.objects.filter(student=request.user)

    return render(request, 'students/my_achievements.html', {
        'achievements': achievements
    })

@login_required(login_url='students:student_login')
def edit_achievement(request, id):

    achievement = get_object_or_404(Achievement, id=id, student=request.user)

    if request.method == "POST":
        form = AchievementForm(request.POST, request.FILES, instance=achievement)
        if form.is_valid():
            form.save()
            messages.success(request, "Achievement updated successfully")
            return redirect('students:my_achievements')

    else:
        form = AchievementForm(instance=achievement)

    return render(request, 'students/edit_achievement.html', {'form': form})

@login_required(login_url='students:student_login')
def delete_achievement(request, id):

    achievement = get_object_or_404(Achievement, id=id, student=request.user)

    achievement.delete()
    messages.success(request, "Achievement deleted successfully")

    return redirect('students:my_achievements')