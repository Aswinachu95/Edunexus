from django.db import models
from django.contrib.auth.models import User
from teachers.models import TeacherProfile

class AlumniProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    linkedin_profile = models.URLField(blank=True, null=True, help_text="Enter your LinkedIn profile URL")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class CareerGuidance(models.Model):

    alumni = models.ForeignKey(AlumniProfile,on_delete=models.CASCADE, related_name="guidance_posts")
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.alumni.full_name}"
    
class AlumniJobPost(models.Model):

    STATUS_CHOICES = [
        ('Pending','Pending'),
        ('Approved','Approved'),
        ('Rejected','Rejected')
    ]

    alumni = models.ForeignKey('AlumniProfile', on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    salary = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    deadline = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    approved_by = models.ForeignKey(TeacherProfile, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name} - {self.role}"