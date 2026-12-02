from django.contrib import admin

from .models import Building, College, Course, Faculty, Institution, Program, Room, Section, Term


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'college', 'section_prefix')
    list_filter = ('college',)


@admin.register(Building)
class BuildingAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'college')


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('code', 'building', 'room_type', 'capacity', 'in_charge', 'is_active')
    list_filter = ('building', 'room_type', 'is_active')
    search_fields = ('code',)


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'short_name', 'home_program', 'employment_type', 'academic_rank', 'is_active')
    list_filter = ('home_program', 'employment_type', 'is_active')
    search_fields = ('full_name', 'short_name')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'program', 'year_level', 'semester', 'lec_hours', 'lab_hours', 'lab_groups')
    list_filter = ('program', 'year_level', 'semester')
    search_fields = ('code', 'title')


@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'is_current')


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('code', 'program', 'term', 'adviser', 'size')
    list_filter = ('program', 'term')


admin.site.register(Institution)
