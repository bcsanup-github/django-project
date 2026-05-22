# marketplace/admin.py
from django.contrib import admin
from .models import Profile, Job, Bid

admin.site.register(Profile)
admin.site.register(Job)
admin.site.register(Bid)
