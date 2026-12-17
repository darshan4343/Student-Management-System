
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student
from .forms import StudentForm


# 1. Add Student
def add_student(request):

    if request.method == 'POST':

        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():

            form.save()

            messages.success(request, 'Student added successfully!')

            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form
    })


# 2. View All Students
def student_list(request):

    students = Student._default_manager.all()

    return render(request, 'students/student_list.html', {
        'students': students
    })


# 3. View Student Details
def student_details(request, id):

    student = get_object_or_404(Student, id=id)

    return render(request, 'students/student_details.html', {
        'student': student
    })


# 4. Update Student
def update_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():

            form.save()

            messages.success(request, 'Student updated successfully!')

            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'student': student
    })


# 5. Delete Student
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.delete()

        messages.success(request, 'Student deleted successfully!')

        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })
