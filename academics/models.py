"""Institution, people, catalog and term records that schedules are built from."""
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import models


class College(models.Model):
    code = models.CharField(max_length=20, unique=True, help_text='e.g. COE, CCIS, CTE, CBT, CAS')
    name = models.CharField(max_length=200, help_text='e.g. College of Engineering')

    class Meta:
        ordering = ['code']

    def __str__(self):
        return f'{self.code} — {self.name}'

    @property
    def dean(self):
        return self.users.filter(role='dean', is_active=True).first()

    @property
    def logo(self):
        """Static path of the college logo (static/img/colleges/<code>.png|svg|jpg|webp), or '' if none yet."""
        from django.contrib.staticfiles import finders
        for ext in ('png', 'svg', 'webp', 'jpg', 'jpeg'):
            path = f'img/colleges/{self.code.lower()}.{ext}'
            if finders.find(path):
                return path
        return ''


class Program(models.Model):
    college = models.ForeignKey(College, on_delete=models.PROTECT, related_name='programs')
    code = models.CharField(max_length=20, unique=True, help_text='e.g. BSCPE, BSIT, BSED-MATH')
    name = models.CharField(max_length=200)
    section_prefix = models.CharField(
        max_length=10, blank=True,
        help_text='Prefix used in section codes, e.g. "IT" gives IT1A. Defaults to the code without "BS".')
    is_faculty_group = models.BooleanField(
        default=False, db_default=False,
        help_text='A teaching group, not a degree program (e.g. the CAS GE faculty). It holds teachers and can '
                  'take requests, but has no students or sections and is left out of program lists and counts.')

    class Meta:
        ordering = ['college__code', 'code']

    def __str__(self):
        return self.code

    @property
    def prefix(self):
        if self.section_prefix:
            return self.section_prefix
        code = self.code.upper()
        return code[2:] if code.startswith('BS') and len(code) > 2 else code

    @property
    def chair(self):
        return self.chairs.filter(role='chair', is_active=True).first()


class Building(models.Model):
    code = models.CharField(max_length=20, unique=True, help_text='e.g. EB, CTE, SB, COT')
    name = models.CharField(max_length=150, help_text='e.g. Engineering Building')
    college = models.ForeignKey(
        College, null=True, blank=True, on_delete=models.SET_NULL, related_name='buildings',
        help_text='College that gets priority in this building. Others may still use free rooms.')

    class Meta:
        ordering = ['code']

    def __str__(self):
        return f'{self.code} — {self.name}'


class Room(models.Model):
    LECTURE, LAB = 'lecture', 'lab'
    TYPE_CHOICES = [(LECTURE, 'Lecture room'), (LAB, 'Laboratory')]

    building = models.ForeignKey(Building, null=True, blank=True, on_delete=models.SET_NULL, related_name='rooms')
    code = models.CharField(max_length=40, unique=True, help_text='As printed, e.g. EB 204')
    room_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default=LECTURE)
    capacity = models.PositiveIntegerField(null=True, blank=True)
    in_charge = models.ForeignKey(
        Program, null=True, blank=True, on_delete=models.SET_NULL, related_name='rooms_in_charge',
        help_text='Program printed as "Room In-Charge" on the utilization form.')
    is_active = models.BooleanField(default=True)
    notes = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['code']

    def __str__(self):
        return self.code

    @property
    def is_lab(self):
        return self.room_type == self.LAB

    @property
    def owner_college_id(self):
        return self.building.college_id if self.building_id else None


class Faculty(models.Model):
    EMPLOYMENT_CHOICES = [
        ('regular', 'Regular / Permanent'),
        ('temporary', 'Temporary'),
        ('part_time', 'Part-time'),
        ('lecturer', 'Guest Lecturer'),
        ('cos', 'Contract of Service'),
    ]

    full_name = models.CharField(max_length=150, help_text='As printed, e.g. ENGR. NIEL CARLO D. ASGAR')
    short_name = models.CharField(max_length=60, blank=True, help_text='Shown inside timetable blocks, e.g. ENGR. ASGAR')
    home_program = models.ForeignKey(Program, on_delete=models.PROTECT, related_name='faculty')
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_CHOICES, default='regular')
    academic_rank = models.CharField(max_length=100, blank=True)
    educational_qualification = models.TextField(blank=True)
    major_minor_field = models.CharField(max_length=200, blank=True)
    eligibility = models.CharField(max_length=200, blank=True)
    certificates = models.CharField(max_length=300, blank=True, verbose_name='National / International Certificate')
    years_in_service = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['full_name']
        verbose_name_plural = 'faculty'

    def __str__(self):
        return self.full_name

    @property
    def block_name(self):
        if self.short_name:
            return self.short_name
        # "ENGR. NIEL CARLO D. ASGAR, MIT" -> "ENGR. ASGAR"
        parts = self.full_name.split(',')[0].split()
        if not parts:
            return ''
        title = parts[0] if parts[0].rstrip('.').upper() in {'ENGR', 'DR', 'MR', 'MS', 'MRS', 'PROF', 'ATTY', 'ARCH', 'CPA', 'HON', 'SIR', 'MAAM', "MA'AM"} else ''
        surname = [parts[-1]]
        particles = {'DE', 'DEL', 'DELA', 'DELOS', 'LA', 'LOS', 'SAN', 'STA', 'STA.', 'STO', 'STO.', 'VAN', 'VON', 'DI', 'DA'}
        i = len(parts) - 2
        while i > (1 if title else 0) and parts[i].upper() in particles:
            surname.insert(0, parts[i])
            i -= 1
        return f'{title} {" ".join(surname)}'.strip().upper()

    @property
    def sort_key(self):
        """For A–Z lists by surname: "ENGR. NIEL CARLO D. ASGAR" sorts under A, not under E for ENGR."""
        parts = self.full_name.split(',')[0].split()
        titles = {'ENGR', 'DR', 'MR', 'MS', 'MRS', 'PROF', 'ATTY', 'ARCH', 'CPA', 'HON', 'SIR', 'MAAM', "MA'AM"}
        if parts and parts[0].rstrip('.').upper() in titles:
            parts = parts[1:]
        if not parts:
            return ('', '')
        particles = {'DE', 'DEL', 'DELA', 'DELOS', 'LA', 'LOS', 'SAN', 'STA', 'STA.', 'STO', 'STO.', 'VAN', 'VON', 'DI', 'DA'}
        i = len(parts) - 1
        while i > 0 and parts[i - 1].upper() in particles:
            i -= 1
        return (' '.join(parts[i:]).upper(), ' '.join(parts[:i]).upper())


class Course(models.Model):
    SEMESTER_CHOICES = [('1st', '1st Semester'), ('2nd', '2nd Semester'), ('summer', 'Summer')]

    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='courses')
    curriculum = models.CharField(max_length=60, blank=True, help_text='Curriculum label, e.g. 2025 Curricula')
    effective_year = models.PositiveSmallIntegerField(
        null=True, blank=True, verbose_name='First used by freshmen of A.Y.',
        help_text='Start year of the school year whose freshmen first use this curriculum, e.g. 2026 for '
                  'A.Y. 2026-2027. Older batches keep their own curriculum until they graduate. '
                  'Leave blank if the course applies to every batch.')
    code = models.CharField(max_length=30, help_text='e.g. IT 101, CpE 263')
    title = models.CharField(max_length=200)
    nf_code = models.CharField(max_length=20, blank=True, help_text='NF code printed beside the title, e.g. 542202')
    year_level = models.PositiveSmallIntegerField()
    semester = models.CharField(max_length=10, choices=SEMESTER_CHOICES)
    sort_order = models.PositiveSmallIntegerField(
        default=0, db_default=0, help_text='Position within its semester, as printed in the prospectus (0 = sort by code).')
    lec_units = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    lab_units = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    lec_hours = models.DecimalField(max_digits=4, decimal_places=1, default=0, help_text='Lecture contact hours per week')
    lab_hours = models.DecimalField(max_digits=4, decimal_places=1, default=0, help_text='Laboratory contact hours per week')
    lab_groups = models.PositiveSmallIntegerField(
        default=1, help_text='Split each section into this many lab groups (2 gives e.g. IT1A1 and IT1A2).')
    is_major = models.BooleanField(default=True)
    needs_room = models.BooleanField(default=True, help_text='Uncheck for NSTP, PE fields, etc. that are printed with "TBA".')
    service_college = models.ForeignKey(
        College, null=True, blank=True, on_delete=models.SET_NULL, related_name='service_courses',
        verbose_name='Instructor from',
        help_text="College that provides the instructor, e.g. CAS for GE subjects. Leave blank if the program's own "
                  'faculty teach it. Classes of this subject become requests to that college every semester.')

    class Meta:
        ordering = ['program__code', 'year_level', 'semester', 'sort_order', 'code']
        constraints = [
            models.UniqueConstraint(fields=['program', 'curriculum', 'code'], name='uq_course_per_curriculum'),
        ]

    def __str__(self):
        return f'{self.code} — {self.title}'

    @property
    def units(self):
        return (self.lec_units or Decimal(0)) + (self.lab_units or Decimal(0))

    def clean(self):
        if self.lec_hours == 0 and self.lab_hours == 0:
            raise ValidationError('A course needs lecture or laboratory hours.')


def curriculum_year(program, year_level, school_year):
    """Which curriculum (its effective_year) a batch follows.

    A Year N section in A.Y. S entered as freshmen in S-(N-1); it follows the newest curriculum that had
    started by then. E.g. with 2022 and 2026 curricula, in A.Y. 2027-2028 Year 1-2 use 2026, Year 3-4 use 2022.
    Returns None when the program has no dated curricula (then every course applies).
    """
    years = sorted(set(program.courses.exclude(effective_year=None).values_list('effective_year', flat=True)))
    if not years:
        return None
    try:
        entered = int(str(school_year)[:4]) - (int(year_level) - 1)
    except ValueError:
        return years[-1]
    started = [y for y in years if y <= entered]
    return started[-1] if started else years[0]


def curriculum_courses(program, year_level, semester, school_year):
    """The courses a Year N section takes in this semester, from the curriculum its batch follows."""
    qs = program.courses.filter(year_level=year_level, semester=semester)
    year = curriculum_year(program, year_level, school_year)
    if year is not None:
        qs = qs.filter(models.Q(effective_year=year) | models.Q(effective_year=None))
    return qs


class Term(models.Model):
    SEMESTER_CHOICES = Course.SEMESTER_CHOICES
    SEMESTER_WORDS = {'1st': 'First Semester', '2nd': 'Second Semester', 'summer': 'Summer'}

    school_year = models.CharField(max_length=9, help_text='e.g. 2025-2026')
    semester = models.CharField(max_length=10, choices=SEMESTER_CHOICES)
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ['-school_year', '-semester']
        constraints = [models.UniqueConstraint(fields=['school_year', 'semester'], name='uq_term')]

    def __str__(self):
        return f'{self.get_semester_display()}, A.Y. {self.school_year}'

    @property
    def form_label(self):
        return f'{self.SEMESTER_WORDS[self.semester]}, A.Y. {self.school_year}'

    @property
    def short_label(self):
        return f'{self.semester} Sem {self.school_year}' if self.semester != 'summer' else f'Summer {self.school_year}'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.is_current:
            Term.objects.exclude(pk=self.pk).update(is_current=False)


class Section(models.Model):
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='sections')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name='sections')
    year_level = models.PositiveSmallIntegerField()
    letter = models.CharField(max_length=5, help_text='e.g. A')
    adviser = models.ForeignKey(Faculty, null=True, blank=True, on_delete=models.SET_NULL, related_name='advisory_sections')
    size = models.PositiveIntegerField(null=True, blank=True, help_text='Number of students (for room capacity).')

    class Meta:
        ordering = ['program__code', 'year_level', 'letter']
        constraints = [
            models.UniqueConstraint(fields=['program', 'term', 'year_level', 'letter'], name='uq_section'),
        ]

    def __str__(self):
        return self.code

    @property
    def code(self):
        return f'{self.program.prefix}{self.year_level}{self.letter}'.upper()


class Institution(models.Model):
    """Single row of print settings shared by every form."""

    university_name = models.CharField(max_length=200, default='SURIGAO DEL NORTE STATE UNIVERSITY')
    vpaa_name = models.CharField(max_length=150, default='RONITA E. TALINGTING, PhD')
    vpaa_title = models.CharField(max_length=150, default='VP for Academic Affairs')
    faculty_load_code = models.CharField(max_length=40, default='FM-SNSU-ACAD-07-2')
    class_program_code = models.CharField(max_length=40, default='FM-SNSU-ACAD-07-1')
    room_utilization_code = models.CharField(max_length=40, default='FM-SNSU-ACAD-07-3')
    revision_no = models.CharField(max_length=10, default='00')
    effective_date = models.CharField(max_length=40, default='14 December 2022')

    class Meta:
        verbose_name = 'Institution & form settings'
        verbose_name_plural = 'Institution & form settings'

    def __str__(self):
        return 'Institution & form settings'

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
