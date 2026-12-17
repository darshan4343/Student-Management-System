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

    # Search by name, email, phone or course
    search_query = request.GET.get('q', '')

    if search_query:
        students = students.filter(
            name__icontains=search_query
        ) | students.filter(
            email__icontains=search_query
        ) | students.filter(
            phone__icontains=search_query
        ) | students.filter(
            course__icontains=search_query
        )

    # Filter by course
    selected_course = request.GET.get('course', '')

    if selected_course:
        students = students.filter(course=selected_course)

    # Filter by gender
    selected_gender = request.GET.get('gender', '')

    if selected_gender:
        students = students.filter(gender=selected_gender)

    # Sorting
    sort_by = request.GET.get('sort', 'newest')

    if sort_by == 'name':
        students = students.order_by('name')

    elif sort_by == 'oldest':
        students = students.order_by('created_date')

    else:
        students = students.order_by('-created_date')

    # Course choices for filter
    courses = Student.objects.values_list(
        'course', flat=True
    ).distinct()

    return render(request, 'students/student_list.html', {
        'students': students,
        'courses': courses,
        'search_query': search_query,
        'selected_course': selected_course,
        'selected_gender': selected_gender,
        'sort_by': sort_by,
        'gender_choices': Student.GENDER_CHOICES,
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
    # Total number of students
    total_students = Student.objects.count()

    # Total number of different courses
    total_courses = Student.objects.values('course').distinct().count()

    # Recently registered students
    recent_students = Student.objects.order_by(
        '-created_date'
    )[:5]

    # Course-wise student count
    course_summary = Student.objects.values(
        'course'
    ).annotate(
        total=Count('id')
    ).order_by('course')

    return render(request, 'dashboard.html', {
        'total_students': total_students,
        'total_courses': total_courses,
        'recent_students': recent_students,
        'course_summary': course_summary,
    })
