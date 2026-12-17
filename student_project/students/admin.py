from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'phone',
        'course',
        'gender',
        'created_date',
    )
    
    list_display_links = ('name',)

    search_fields = ('name', 'email', 'phone')

    list_filter = ('course', 'gender')

    ordering = ('-created_date',)
