from django.contrib.auth.decorators import (
    login_required,
    permission_required
)
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student
from .forms import StudentForm
from django.db.models import Count


@login_required
@permission_required('students.add_student', raise_exception=True)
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


@login_required
@permission_required('students.student_list', raise_exception=True)
def student_list(request):

    students = Student.objects.all()

    return render(request, 'students/student_list.html', {
        'students': students
    })


@login_required
def student_details(request, id):

    student = get_object_or_404(Student, id=id)

    return render(request, 'students/student_details.html', {
        'student': student
    })


@login_required
@permission_required('students.update_student', raise_exception=True)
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


@login_required
@permission_required('students.delete_student', raise_exception=True)
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.delete()

        messages.success(request, 'Student deleted successfully!')

        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')
