from django.db import models

class Student(models.Model):
    first_name = models.CharField(_('first_name'),max_length=30)
    last_name = models.CharField(_('last_name'),max_length=30)
    date_of_birth = models.DateField(_('date_of_birth'))
    email = models.EmailField(_('email'), unique=True)
    phone_number = models.CharField(_('phone_number'), max_length=15, blank=True, null=True)