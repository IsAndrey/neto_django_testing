from django.contrib import admin

from .models import Student, Course

# Register your models here.


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    pass


class StudentInline(admin.TabularInline):
    model = Course.students.through
    extra = 5


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    inlines = [StudentInline]
    filter_horizontal = ('students',)