from django.shortcuts import render
from .forms import StudentForm


def add_student(request):

    if request.method == 'POST':

        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():

            form.save()

            return render(request, 'students/student_form.html', {
                'form': StudentForm(),
                'success': 'Student added successfully!'
            })

    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form
    })