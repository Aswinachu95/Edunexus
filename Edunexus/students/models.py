from django.contrib.auth.models import User
from django.db import models
from django.conf import settings

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    department = models.ForeignKey(Department,on_delete=models.CASCADE,related_name="courses")
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.department.name})"

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    register_number = models.CharField(max_length=30,unique=True)
    department = models.ForeignKey(Department,on_delete=models.CASCADE,related_name="students")
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name="students",null=True,blank=True)
    year = models.IntegerField()
    phone_number = models.CharField(max_length=10,default='0000000000')

    def __str__(self):
        return f"{self.user.username} - {self.register_number}"
    
class PlacementOpportunity(models.Model):

    company_name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    salary = models.CharField(max_length=100, blank=True)
    deadline = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True)

    def __str__(self):
        return f"{self.company_name} - {self.role}"
    
class JobApplication(models.Model):

    STATUS_CHOICES = [
        ('Applied','Applied'),
        ('Under Review','Under Review'),
        ('Shortlisted','Shortlisted'),
        ('Interview','Interview'),
        ('Selected','Selected'),
        ('Rejected','Rejected')
    ]

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        'teachers.JobOpening',
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    alumni_job = models.ForeignKey(
        'alumni.AlumniJobPost',
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Applied'
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.job:
            return f"{self.student.user.username} - {self.job.company_name}"
        else:
            return f"{self.student.user.username} - {self.alumni_job.company_name}"


class Achievement(models.Model):

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='achievements/', blank=True, null=True)
    url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.student.username}"



class PlacementStatus(models.Model):

    STATUS_CHOICES = [
    ('Applied','Applied'),
    ('Under Review','Under Review'),
    ('Shortlisted','Shortlisted'),
    ('Interview Scheduled','Interview Scheduled'),
    ('Interview Completed','Interview Completed'),
    ('Selected','Selected'),
    ('Rejected','Rejected'),
    ('Offer Released','Offer Released'),
    ('Offer Accepted','Offer Accepted'),
]

    student = models.OneToOneField(StudentProfile, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200, blank=True)
    role = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Not Placed')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.user.username} - {self.status}"
    
class EventRegistration(models.Model):

    event = models.ForeignKey('teachers.Event', on_delete=models.CASCADE)
    student = models.ForeignKey('students.StudentProfile', on_delete=models.CASCADE)
    event_name = models.CharField(max_length=255)
    student_name = models.CharField(max_length=255)
    department = models.CharField(max_length=255)
    course = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.event_name}"