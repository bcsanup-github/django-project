from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    USER_TYPES = (('client', 'Client'), ('freelancer', 'Freelancer'))
    user = models.OneToOneField(User, on_delete=models.CASCADE) # Fixed typo here from previous message
    user_type = models.CharField(max_length=10, choices=USER_TYPES)
    skills = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.user_type}"

class Job(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    budget = models.IntegerField()
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jobs')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Bid(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='bids')
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bids')
    amount = models.IntegerField()
    proposal = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
