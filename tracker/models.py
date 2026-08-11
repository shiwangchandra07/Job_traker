from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


class Application(models.Model):
    APPLICATION_TYPE_CHOICES = [
        ('job', 'Job'),
        ('internship', 'Internship'),
    ]

    STATUS_CHOICES = [
        ('applied', 'Applied'),
        ('shortlisted', 'Shortlisted'),
        ('interview', 'Interview Scheduled'),
        ('offer', 'Offer Received'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    company_name = models.CharField(max_length=150)
    role_title = models.CharField(max_length=150)
    application_type = models.CharField(max_length=20, choices=APPLICATION_TYPE_CHOICES, default='job')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    application_date = models.DateField()
    deadline = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=120, blank=True)
    job_link = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-application_date', '-created_at']

    def __str__(self):
        return f"{self.role_title} @ {self.company_name} ({self.get_status_display()})"

    def get_absolute_url(self):
        return reverse('application_detail', kwargs={'pk': self.pk})
