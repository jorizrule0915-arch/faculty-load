"""The one authoritative schedule. Faculty Load, Class Program and Room Utilization are all read from here."""
from decimal import Decimal

from django.conf import settings
from django.db import models

from academics.models import Course, Faculty, Program, Room, Section, Term

from . import timegrid


class FacultyTermLoad(models.Model):
    """Per-term numbers on the top half of the Faculty Load form that the chair enters."""

    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='term_loads')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='faculty_loads')
    designation = models.CharField(max_length=150, blank=True, help_text='e.g. Program Chair')
    designation_hours = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    teaching_load_hours = models.DecimalField(
        max_digits=5, decimal_places=1, default=Decimal('21'),
        help_text='Regular teaching load after deloading (e.g. 21, or 15 when 6 hours are deloaded).')
    consultation_hours = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    research_hours = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    other_duties_hours = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    extension_hours = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    compensatory_credit = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    average_class_size = models.CharField(max_length=20, blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['faculty', 'term'], name='uq_faculty_term_load')]

    def __str__(self):
        return f'{self.faculty} — {self.term}'

    @property
    def total_faculty_load(self):
        return (self.designation_hours + self.teaching_load_hours + self.consultation_hours
                + self.research_hours + self.other_duties_hours + self.extension_hours)


class ClassOffering(models.Model):
    """One class to be taught this term: a course for a section (or one lab group of it)."""

    REGULAR, EXTRA, SERVICE, CTO = 'regular', 'extra', 'service', 'cto'
    CATEGORY_CHOICES = [(REGULAR, 'Regular Load'), (EXTRA, 'Extra Load'), (SERVICE, 'Service Credit'), (CTO, 'CTO')]
    OUTSIDE_REGULAR = (EXTRA, SERVICE, CTO)  # not part of the 8–5 regular load; scheduled after 5 PM

    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='offerings')
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='offerings')
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name='offerings')
    group = models.PositiveSmallIntegerField(default=0, help_text='0 = whole section; 1, 2… = lab group')
    instructor = models.ForeignKey(Faculty, null=True, blank=True, on_delete=models.SET_NULL, related_name='offerings')
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default=REGULAR)
    lec_units = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    lab_units = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    lec_hours = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    lab_hours = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    preferred_room = models.ForeignKey(Room, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    request_college = models.ForeignKey(
        'academics.College', null=True, blank=True, on_delete=models.SET_NULL, related_name='+',
        help_text='Ask this college for the instructor of this one class (when the subject itself is not marked).')
    combined_into = models.ForeignKey(
        'self', null=True, blank=True, on_delete=models.SET_NULL, related_name='combined',
        help_text='Combined class: this section attends the meetings of that class (one load for the instructor).')

    class Meta:
        ordering = ['section__year_level', 'section__letter', 'course__code', 'group']
        constraints = [
            models.UniqueConstraint(fields=['section', 'course', 'group'], name='uq_offering'),
        ]

    def __str__(self):
        return f'{self.course.code} {self.section_label}'

    @property
    def program(self):
        return self.section.program

    @property
    def own_label(self):
        return f'{self.section.code}{self.group}' if self.group else self.section.code

    @property
    def section_label(self):
        """CPE3A, CPE1A1, or CPE3A/3B for a combined class."""
        label = self.own_label
        prefix = self.section.program.prefix.upper()
        for c in self.combined.all():
            other = c.own_label
            label += '/' + (other[len(prefix):] if other.startswith(prefix) else other)
        return label

    @property
    def is_combined_child(self):
        return self.combined_into_id is not None

    @property
    def requested_college(self):
        """The college asked to provide the instructor (e.g. CAS for a GE subject), or None for own faculty."""
        c = self.request_college or self.course.service_college
        return c if c and c.pk != self.section.program.college_id else None

    @property
    def source(self):
        """The offering whose meetings this class attends."""
        return self.combined_into if self.combined_into_id else self

    def member_keys(self):
        """(section_id, group) of every section attending this class."""
        return [(self.section_id, self.group)] + [(c.section_id, c.group) for c in self.combined.all()]

    @property
    def units(self):
        return self.lec_units + self.lab_units

    @property
    def hours(self):
        return self.lec_hours + self.lab_hours

    @property
    def is_lab(self):
        return self.lab_hours > 0 and self.lec_hours == 0

    @property
    def needs_lab_room(self):
        return self.lab_hours > 0

    def scheduled_minutes(self):
        return sum(m.end - m.start for m in self.source.meetings.all())

    @property
    def required_minutes(self):
        return int(self.hours * 60)


class Meeting(models.Model):
    """One block on the timetable: a day, a time range and a room."""

    offering = models.ForeignKey(ClassOffering, on_delete=models.CASCADE, related_name='meetings')
    day = models.PositiveSmallIntegerField(choices=timegrid.DAY_CHOICES)
    start = models.PositiveSmallIntegerField(help_text='Minutes after midnight')
    end = models.PositiveSmallIntegerField(help_text='Minutes after midnight')
    room = models.ForeignKey(Room, null=True, blank=True, on_delete=models.SET_NULL, related_name='meetings')
    locked = models.BooleanField(default=False, help_text='Locked blocks are kept when auto-scheduling again.')
    note = models.CharField(max_length=300, blank=True, help_text='Why the scheduler placed it here.')

    class Meta:
        ordering = ['day', 'start']

    def __str__(self):
        return f'{self.offering} {timegrid.DAY_SHORT[self.day]} {timegrid.fmt_range(self.start, self.end)}'

    @property
    def minutes(self):
        return self.end - self.start


class FacultyBlock(models.Model):
    """Time an instructor cannot teach: designation duties, meetings, or other unavailability."""

    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='blocks')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='faculty_blocks')
    day = models.PositiveSmallIntegerField(choices=timegrid.DAY_CHOICES)
    start = models.PositiveSmallIntegerField()
    end = models.PositiveSmallIntegerField()
    label = models.CharField(max_length=80, default='Other Related Duties')

    class Meta:
        ordering = ['day', 'start']


class ProgramSchedule(models.Model):
    """Status of one program's schedule for one term."""

    DRAFT, FINAL = 'draft', 'final'
    STATUS_CHOICES = [(DRAFT, 'Draft'), (FINAL, 'Final')]

    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='schedules')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='program_schedules')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=DRAFT)
    finalized_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    finalized_at = models.DateTimeField(null=True, blank=True)
    # Start-of-term welcome: '' = not answered yet, 'reused' = carried over from a past term, 'fresh' = start from scratch.
    setup_choice = models.CharField(max_length=10, blank=True)
    reused_from = models.ForeignKey(Term, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    reuse_report = models.JSONField(default=dict, blank=True)
    report_dismissed = models.BooleanField(default=False)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['program', 'term'], name='uq_program_schedule')]

    @classmethod
    def for_(cls, program, term):
        obj, _ = cls.objects.get_or_create(program=program, term=term)
        return obj

    @property
    def is_final(self):
        return self.status == self.FINAL


class SolverRun(models.Model):
    """A record of one auto-schedule run and the issues it reported."""

    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='solver_runs')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='solver_runs')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name='+')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)
    placed = models.PositiveIntegerField(default=0)
    unplaced = models.PositiveIntegerField(default=0)
    seconds = models.FloatField(default=0)
    issues = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ['-created_at']
