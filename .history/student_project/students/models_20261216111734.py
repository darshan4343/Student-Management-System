from django.db import models

# Create your models here.


class Student(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    age = models.PositiveIntegerField()

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    course = models.CharField(max_length=100)

    address = models.TextField(blank=True, null=True)

    profile_photo = models.ImageField(
        upload_to='student_photos/',
        blank=True,
        null=True
    )

    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.name)
