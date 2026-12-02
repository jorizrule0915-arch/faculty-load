from django.contrib import admin

from .models import ClassOffering, FacultyBlock, FacultyTermLoad, Meeting, ProgramSchedule, SolverRun


class MeetingInline(admin.TabularInline):
    model = Meeting
    extra = 0


@admin.register(ClassOffering)
class ClassOfferingAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'term', 'instructor', 'category', 'lec_hours', 'lab_hours')
    list_filter = ('term', 'section__program', 'category')
    list_select_related = ('term', 'instructor', 'course', 'section__program')
    raw_id_fields = ('combined_into',)
    inlines = [MeetingInline]

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('combined__section')


@admin.register(FacultyTermLoad)
class FacultyTermLoadAdmin(admin.ModelAdmin):
    list_display = ('faculty', 'term', 'designation', 'teaching_load_hours')
    list_filter = ('term',)


admin.site.register(FacultyBlock)
admin.site.register(ProgramSchedule)
admin.site.register(SolverRun)
