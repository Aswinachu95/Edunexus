from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count

from .models import TeacherProfile, JobOpening, Event,Announcement
from students.models import Department, JobApplication, Achievement
from alumni.models import AlumniJobPost

def teacher_register(request):

    departments = Department.objects.all()

    if request.method == 'POST':

        username = request.POST['username']
        teacher_number = request.POST['teacher_number']
        department_id = request.POST['department']
        email = request.POST['email']
        phone_number = request.POST['phone_number']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('teachers:teacher_register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('teachers:teacher_register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('teachers:teacher_register')

        if TeacherProfile.objects.filter(teacher_number=teacher_number).exists():
            messages.error(request, "Teacher number already exists")
            return redirect('teachers:teacher_register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        department = Department.objects.get(id=department_id)

        TeacherProfile.objects.create(
            user=user,
            teacher_number=teacher_number,
            department=department,
            phone_number=phone_number
        )

        messages.success(request, "Teacher registered successfully")
        return redirect('teachers:teacher_login')

    return render(request, 'teachers/teacher_register.html', {
        'departments': departments
    })


def teacher_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('teachers:teacher_dashboard')

        messages.error(request, "Invalid login details")
        return redirect('teachers:teacher_login')

    return render(request, 'teachers/teacher_login.html')


def teacher_logout(request):

    logout(request)
    return redirect('teachers:teacher_login')

def view_applications(request, job_id):

    job = JobOpening.objects.get(id=job_id)

    applications = JobApplication.objects.filter(job=job)

    return render(
        request,
        "teachers/view_applications.html",
        {
            "job": job,
            "applications": applications
        }
    )

def manage_applications(request):

    teacher = TeacherProfile.objects.get(user=request.user)

    jobs = JobOpening.objects.filter(
        posted_by=teacher
    ).annotate(
        application_count=Count('jobapplication')
    )

    return render(
        request,
        "teachers/manage_applications.html",
        {"jobs": jobs}
    )


@login_required(login_url='teachers:teacher_login')
def teacher_dashboard(request):

    teacher = TeacherProfile.objects.get(user=request.user)

    jobs = JobOpening.objects.filter(
        posted_by=teacher
    ).annotate(
        application_count=Count('jobapplication')
    )

    return render(
        request,
        "teachers/teacher_dashboard.html",
        {
            "teacher": teacher,
            "jobs": jobs
        }
    )


@login_required(login_url='teachers:teacher_login')
def add_job(request):

    teacher = TeacherProfile.objects.get(user=request.user)

    if request.method == "POST":

        JobOpening.objects.create(
            company_name=request.POST['company'],
            role=request.POST['role'],
            location=request.POST['location'],
            salary=request.POST['salary'],
            description=request.POST['description'],
            deadline=request.POST['deadline'],
            posted_by=teacher
        )

        messages.success(request, "Job Posted Successfully")
        return redirect('teachers:teacher_dashboard')

    return render(request, 'teachers/add_job.html')


@login_required(login_url='teachers:teacher_login')
def delete_job(request, id):

    job = JobOpening.objects.get(id=id)
    job.delete()

    messages.success(request, "Job Deleted Successfully")
    return redirect('teachers:teacher_dashboard')


@login_required(login_url='teachers:teacher_login')
def add_event(request):

    teacher = get_object_or_404(TeacherProfile, user=request.user)

    if request.method == "POST":

        title = request.POST.get('title')
        description = request.POST.get('description')
        venue = request.POST.get('venue')
        date = request.POST.get('date')
        poster = request.FILES.get('poster')

        Event.objects.create(
            title=title,
            description=description,
            venue=venue,
            date=date,
            poster=poster,
            uploaded_by=teacher
        )

        messages.success(request, "Event Added Successfully")

        return redirect('teachers:teacher_dashboard')

    return render(request, 'teachers/add_event.html')


@login_required(login_url='teachers:teacher_login')
def manage_events(request):

    teacher = TeacherProfile.objects.get(user=request.user)

    events = Event.objects.filter(uploaded_by=teacher)

    return render(
        request,
        'teachers/manage_events.html',
        {'events': events}
    )

@login_required(login_url='teachers:teacher_login')
def edit_event(request, id):

    teacher = TeacherProfile.objects.get(user=request.user)

    event = get_object_or_404(Event, id=id, uploaded_by=teacher)

    if request.method == "POST":

        event.title = request.POST.get('title')
        event.description = request.POST.get('description')
        event.venue = request.POST.get('venue')
        event.date = request.POST.get('date')

        if request.FILES.get('poster'):
            event.poster = request.FILES.get('poster')

        event.save()

        messages.success(request, "Event Updated Successfully")

        return redirect('teachers:manage_events')

    return render(request, 'teachers/edit_event.html', {'event': event})


@login_required(login_url='teachers:teacher_login')
def delete_event(request, id):

    teacher = TeacherProfile.objects.get(user=request.user)
    event = get_object_or_404(Event, id=id, uploaded_by=teacher)
    event.delete()

    messages.success(request, "Event Deleted Successfully")

    return redirect('teachers:manage_events')

@login_required(login_url='teachers:teacher_login')
def announcements(request):

    announcements = Announcement.objects.all().order_by('-created_at')

    return render(request, 'teachers/announcements.html', {
        'announcements': announcements
    })

@login_required(login_url='teachers:teacher_login')
def add_announcement(request):

    teacher = TeacherProfile.objects.get(user=request.user)

    if request.method == "POST":

        title = request.POST.get("title")
        description = request.POST.get("description")

        Announcement.objects.create(
            title=title,
            description=description,
            posted_by=teacher
        )
        messages.success(request, "Announcement Posted Successfully") 

        return redirect("teachers:teacher_dashboard")

    return render(request, "teachers/add_announcement.html")

@login_required(login_url='teachers:teacher_login')
def manage_announcements(request):

    teacher = TeacherProfile.objects.get(user=request.user)

    announcements = Announcement.objects.filter(posted_by=teacher)

    return render(
        request,
        "teachers/manage_announcements.html",
        {"announcements": announcements},
    )

@login_required(login_url='teachers:teacher_login')
def edit_announcement(request, id):

    teacher = TeacherProfile.objects.get(user=request.user)

    announcement = get_object_or_404(
        Announcement,
        id=id,
        posted_by=teacher
    )

    if request.method == "POST":

        announcement.title = request.POST.get("title")
        announcement.description = request.POST.get("description")
        announcement.save()

        messages.success(request, "Announcement Updated Successfully")
        return redirect("teachers:manage_announcements")

    return render(
        request,
        "teachers/edit_announcement.html",
        {"announcement": announcement},
    )

@login_required(login_url='teachers:teacher_login')
def delete_announcement(request, id):

    teacher = TeacherProfile.objects.get(user=request.user)

    announcement = get_object_or_404(
        Announcement,
        id=id,
        posted_by=teacher
    )

    announcement.delete()
    messages.success(request, "Announcement Deleted Successfully")
    
    return redirect("teachers:manage_announcements")

from students.models import PlacementStatus

@login_required(login_url='teachers:teacher_login')
def view_placements(request):

    placements = JobApplication.objects.select_related(
        'student__user',
        'job',
        'alumni_job'
    )

    return render(
        request,
        "teachers/view_placements.html",
        {"placements": placements}
    )

@login_required(login_url='teachers:teacher_login')
def approve_alumni_jobs(request):

    jobs = AlumniJobPost.objects.filter(status="Pending")

    return render(
        request,
        "teachers/approve_alumni_jobs.html",
        {"jobs": jobs}
    )

@login_required
def approve_job(request, id):

    job = AlumniJobPost.objects.get(id=id)

    print("Before:", job.status)  # 🔍 DEBUG

    job.status = "Approved"
    job.approved_by = TeacherProfile.objects.get(user=request.user)
    job.save()

    print("After:", job.status)  # 🔍 DEBUG

    messages.success(request,"Job approved successfully")

    return redirect("teachers:approve_alumni_jobs")

@login_required
def reject_job(request, id):

    job = AlumniJobPost.objects.get(id=id)

    job.status = "Rejected"
    job.save()

    messages.error(request,"Job rejected")

    return redirect("teachers:approve_alumni_jobs")


def view_achievements(request):
    achievements = Achievement.objects.all().order_by('-created_at')

    return render(request, 'teachers/view_achievements.html', {
        'achievements': achievements
    })

from students.models import EventRegistration

@login_required(login_url='teachers:teacher_login')
def view_event_registrations(request):

    registrations = EventRegistration.objects.select_related(
        'student', 'event'
    )

    return render(
        request,
        "teachers/view_event_registrations.html",
        {"registrations": registrations}
    )