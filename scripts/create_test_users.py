import os
import sys

# Ensure project package is importable
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..', 'lostfound'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lostfound.settings')

import django
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

User = get_user_model()

student, created = User.objects.get_or_create(username='student1@klh.edu.in', defaults={'email':'student1@klh.edu.in'})
if created:
    student.set_password('studentpass')
    student.save()

faculty, created = User.objects.get_or_create(username='faculty1@klh.edu.in', defaults={'email':'faculty1@klh.edu.in', 'is_staff': True})
if created:
    faculty.set_password('facultypass')
    faculty.save()

grp, created = Group.objects.get_or_create(name='Faculty')
grp.user_set.add(faculty)

print('Created/verified users: student1@klh.edu.in / studentpass and faculty1@klh.edu.in / facultypass')
