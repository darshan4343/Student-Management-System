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
        
    def clean_phone(self):

        phone = self.cleaned_data.get('phone')

        if not phone.isdigit():
            raise forms.ValidationError(
                "Phone number must contain digits only."
            )

        if len(phone) < 10:
            raise forms.ValidationError(
                "Phone number must contain at least 10 digits."
            )

        return phone
    