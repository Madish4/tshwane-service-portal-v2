from django.db import models

class Issue(models.Model):
    issue_type = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='issues/', null=True, blank=True)

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.issue_type
