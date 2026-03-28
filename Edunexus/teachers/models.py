from django.contrib.auth.models import User
from django.db import models
from students.models import Department
from django.utils import timezone

class TeacherProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    teacher_number = models.CharField(max_length=30, unique=True)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="teachers"
    )

    # Only this teacher can manage job postings
    is_placement_officer = models.BooleanField(default=False)
    phone_number = models.CharField(max_length=10, default='0000000000')

    def __str__(self):
        role = "Placement Officer" if self.is_placement_officer else "Teacher"
        return f"{self.user.username} - {self.teacher_number} ({role})"

class JobOpening(models.Model):

    company_name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    salary = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    deadline = models.DateField(blank=True, null=True)
    posted_by = models.ForeignKey(
        TeacherProfile,
        on_delete=models.CASCADE,
        related_name="posted_jobs"
    )
    url=models.URLField(max_length=500,blank=True)


    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.company_name} - {self.role}"


class Event(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    venue = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    date = models.DateField()
    poster = models.ImageField(
        upload_to='event_posters/',
        blank=True,
        null=True
    )

    uploaded_by = models.ForeignKey(
        TeacherProfile,
        on_delete=models.CASCADE,
        related_name="uploaded_events"
    )

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.title} - {self.date}"

    
class Notification(models.Model):

    message = models.TextField()
    date = models.DateField(auto_now_add=True)
    posted_by = models.ForeignKey(
        TeacherProfile,
        on_delete=models.CASCADE,
        related_name="posted_notifications"
    )

    def __str__(self):
        return self.message

    
class Announcement(models.Model):

    title = models.TextField()
    description = models.TextField()
    posted_by = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE, related_name="posted_announcements")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title