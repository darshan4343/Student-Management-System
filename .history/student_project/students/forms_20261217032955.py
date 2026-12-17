from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'name',
            'email',
            'phone',
            'age',
            'gender',
            'course',
            'address',
            'profile_photo',
        ]
        
    
    