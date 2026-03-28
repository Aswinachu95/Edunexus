from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import AlumniProfile, CareerGuidance, AlumniJobPost
from django.contrib import messages
from django.contrib.auth import logout

def alumni_register(request):

    if request.method == "POST":

        fullname = request.POST.get("fullname")
        username = request.POST.get("username")
        phone = request.POST.get("phone_number")
        email = request.POST.get("email")
        password = request.POST.get("password")
        linkedin = request.POST.get("linkedin")

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        AlumniProfile.objects.create(
            user=user,
            full_name=fullname,
            phone_number=phone,
            email=email,
            linkedin_profile=linkedin
        )

        return redirect('alumni:alumni_login')

    return render(request, "alumni/alumni_register.html")

def alumni_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user:
            login(request,user)

            return redirect('alumni:alumni_dashboard')

    return render(request,"alumni/alumni_login.html")


from django.contrib.auth.decorators import login_required

@login_required
def alumni_dashboard(request):

    alumni = AlumniProfile.objects.get(user=request.user)

    posts = CareerGuidance.objects.filter(alumni=alumni)

    return render(
        request,
        "alumni/alumni_dashboard.html",
        {
            "alumni": alumni,
            "posts": posts
        }
    )

@login_required
def create_guidance_post(request):

    alumni = AlumniProfile.objects.get(user=request.user)

    if request.method == "POST":

        title = request.POST.get("title")
        content = request.POST.get("content")
        CareerGuidance.objects.create(

            alumni=alumni,
            title=title,
            content=content
        )

        return redirect("alumni:alumni_dashboard")

    return render(request, "alumni/create_post.html")

@login_required
def manage_guidance_posts(request):

    alumni = AlumniProfile.objects.get(user=request.user)

    posts = CareerGuidance.objects.filter(alumni=alumni)

    return render(
        request,
        "alumni/manage_post.html",
        {"posts": posts}
    )

@login_required
def edit_guidance_post(request, id):

    post = CareerGuidance.objects.get(id=id)

    if request.method == "POST":

        post.title = request.POST.get("title")
        post.content = request.POST.get("content")
        post.save()

        return redirect("alumni:alumni_dashboard")

    return render(
        request,
        "alumni/edit_post.html",
        {"post": post}
    )

@login_required
def delete_guidance_post(request, id):

    post = CareerGuidance.objects.get(id=id)
    post.delete()

    return redirect("alumni:alumni_dashboard")

@login_required
def post_job(request):

    alumni = AlumniProfile.objects.get(user=request.user)

    if request.method == "POST":

        AlumniJobPost.objects.create(

            alumni=alumni,
            company_name=request.POST['company'],
            role=request.POST['role'],
            location=request.POST['location'],
            salary=request.POST['salary'],
            description=request.POST['description'],
            deadline=request.POST['deadline'],
            status="Pending"
        )

        messages.success(
            request,
            "Job submitted for placement officer approval"
        )

        return redirect("alumni:alumni_dashboard")

    return render(request,"alumni/post_job.html")


@login_required(login_url='teachers:teacher_login')
def approve_alumni_jobs(request):

    jobs = AlumniJobPost.objects.filter(status="Pending")

    return render(
        request,
        "teachers/approve_alumni_jobs.html",
        {"jobs": jobs}
    )

@login_required(login_url='alumni:alumni_login')
def my_jobs(request):

    jobs = AlumniJobPost.objects.filter(
        alumni=request.user.alumniprofile
    ).order_by('-created_at')

    return render(request, 'alumni/my_jobs.html', {
        'jobs': jobs
    })

@login_required(login_url='alumni:alumni_login')
def edit_job(request, id):

    job = get_object_or_404(
        AlumniJobPost,
        id=id,
        alumni=request.user.alumniprofile
    )

    if job.status == "Approved":
        messages.error(request, "Approved jobs cannot be edited")
        return redirect('alumni:my_jobs')

    if request.method == "POST":

        job.company_name = request.POST.get('company')
        job.role = request.POST.get('role')
        job.location = request.POST.get('location')
        job.salary = request.POST.get('salary')
        job.description = request.POST.get('description')
        job.deadline = request.POST.get('deadline')

        job.status = "Pending"

        job.save()

        messages.success(request, "Job updated and sent for approval")
        return redirect('alumni:my_jobs')

    return render(request, 'alumni/edit_job.html', {'job': job})

@login_required(login_url='alumni:alumni_login')
def delete_job(request, id):

    job = get_object_or_404(
        AlumniJobPost,
        id=id,
        alumni=request.user.alumniprofile
    )

    job.delete()

    messages.success(request, "Job deleted successfully")
    return redirect('alumni:my_jobs')

def alumni_logout(request):
    logout(request)
    return redirect('alumni:alumni_login')