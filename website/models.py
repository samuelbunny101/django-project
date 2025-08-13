from django.db import models

# Create your models here.
class PersonalInfo(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=30, blank=True)
    # age = models.IntegerField(default=0)
# or (nulled=True)

    GENDER_CHOICES = [
        ('MALE', 'male'),
        ('FEMALE', 'female'),
    ]
    gender = models.CharField(max_length=8, choices=GENDER_CHOICES)
    RESIDENCE_CHOICES = [
        ('nairobi', 'Nairobi'),
        ('mombasa', 'Mombasa'),
        ('nakuru', 'Nakuru'),
        ('kisumu', 'Kisumu'),
    ]
    residence = models.JSONField()
    MARITAL_STATUS_CHOICES = [
        ('single', 'Single'),
        ('married', 'Married'),
        ('complicated', 'Complicated'),
        ('open', 'Open'),
    ]
    marital_status = models.CharField(max_length=20, choices=MARITAL_STATUS_CHOICES)
    def __str__(self):
        return f'{self.first_name} {self.last_name}'
