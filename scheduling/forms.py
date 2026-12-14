from django import forms

from academics.models import Building, Course, Faculty, Room, Section, Term

from . import timegrid
from .models import ClassOffering, FacultyBlock, FacultyTermLoad, Meeting


class StyledMixin:
    def _style(self):
        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault('class', 'checkbox')
            elif isinstance(widget, forms.Select):
                widget.attrs.setdefault('class', 'input')
            else:
                widget.attrs.setdefault('class', 'input')


class TermForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = Term
        fields = ['school_year', 'semester', 'is_current']
        widgets = {'school_year': forms.TextInput(attrs={'placeholder': '2026-2027'})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()

    def validate_unique(self):  # an existing term is opened instead (see term_create)
        pass

    def clean_school_year(self):
        """Accept 2026-2027, 2026 - 2027, 2026-27 or just 2026."""
        import re
        raw = self.cleaned_data['school_year']
        m = re.fullmatch(r'\s*(\d{4})\s*(?:[-–/ ]\s*(\d{2}|\d{4}))?\s*', raw or '')
        if not m:
            raise forms.ValidationError('Write the school year like 2026-2027.')
        start = int(m.group(1))
        end = m.group(2)
        if end and int(end[-2:]) != (start + 1) % 100:
            raise forms.ValidationError(f'A school year runs one year, e.g. {start}-{start + 1}.')
        return f'{start}-{start + 1}'


class FacultyForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = Faculty
        fields = ['full_name', 'short_name', 'employment_type', 'academic_rank', 'educational_qualification',
                  'major_minor_field', 'eligibility', 'certificates', 'years_in_service', 'is_active']
        widgets = {'educational_qualification': forms.Textarea(attrs={'rows': 2})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()


class FacultyTermLoadForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = FacultyTermLoad
        fields = ['designation', 'designation_hours', 'teaching_load_hours', 'consultation_hours', 'research_hours',
                  'other_duties_hours', 'extension_hours', 'compensatory_credit', 'average_class_size']
        labels = {'teaching_load_hours': 'Teaching load (regular, after deload)',
                  'designation_hours': 'Designation hours', 'other_duties_hours': 'Other related duties'}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()
        for f in self.fields.values():
            if isinstance(f, forms.DecimalField):
                f.widget.attrs['step'] = '0.5'


class FacultyBlockForm(StyledMixin, forms.ModelForm):
    start = forms.TypedChoiceField(coerce=int, choices=timegrid.time_choices())
    end = forms.TypedChoiceField(coerce=int, choices=timegrid.time_choices())

    class Meta:
        model = FacultyBlock
        fields = ['day', 'start', 'end', 'label']

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()

    def clean(self):
        data = super().clean()
        if data.get('start') is not None and data.get('end') is not None and data['end'] <= data['start']:
            raise forms.ValidationError('End must be after start.')
        return data


class CourseForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = Course
        fields = ['code', 'title', 'nf_code', 'curriculum', 'effective_year', 'year_level', 'semester', 'lec_units', 'lab_units',
                  'lec_hours', 'lab_hours', 'lab_groups', 'is_major', 'needs_room', 'service_college']

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()
        self.fields['service_college'].empty_label = 'Our own faculty'
        self.fields['service_college'].label_from_instance = lambda c: f'{c.code} — {c.name} (request an instructor)'
        self.fields['lec_hours'].required = False
        self.fields['lab_hours'].required = False

    def clean(self):
        data = super().clean()
        # Default contact hours: 1 lecture unit = 1 hour, 1 lab unit = 3 hours.
        if not data.get('lec_hours') and data.get('lec_units'):
            data['lec_hours'] = data['lec_units']
        if not data.get('lab_hours') and data.get('lab_units'):
            data['lab_hours'] = data['lab_units'] * 3
        data['lec_hours'] = data.get('lec_hours') or 0
        data['lab_hours'] = data.get('lab_hours') or 0
        if not data['lec_hours'] and not data['lab_hours']:
            raise forms.ValidationError('Enter lecture or laboratory units/hours.')
        return data


class SectionForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = Section
        fields = ['year_level', 'letter', 'adviser', 'size']

    def __init__(self, *a, program=None, **kw):
        super().__init__(*a, **kw)
        self._style()
        if program is not None:
            self.fields['adviser'].queryset = Faculty.objects.filter(home_program=program, is_active=True)


class RoomForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = Room
        fields = ['code', 'building', 'room_type', 'capacity', 'in_charge', 'is_active', 'notes']

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()


class BuildingForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = Building
        fields = ['code', 'name', 'college']

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()


class MeetingForm(StyledMixin, forms.Form):
    offering = forms.ModelChoiceField(queryset=ClassOffering.objects.none())
    day = forms.TypedChoiceField(coerce=int, choices=timegrid.DAY_CHOICES)
    start = forms.TypedChoiceField(coerce=int, choices=timegrid.time_choices())
    end = forms.TypedChoiceField(coerce=int, choices=timegrid.time_choices())
    room = forms.ModelChoiceField(queryset=Room.objects.filter(is_active=True), required=False)
    locked = forms.BooleanField(required=False, initial=True)
    override = forms.BooleanField(required=False, help_text='Save even with rule warnings')

    def __init__(self, *a, offerings=None, **kw):
        super().__init__(*a, **kw)
        if offerings is not None:
            self.fields['offering'].queryset = offerings
        self.fields['offering'].label_from_instance = (
            lambda o: f'{o.course.code} {o.section_label} — {o.instructor.block_name if o.instructor_id else "no instructor"}')
        self._style()


# --------------------------------------------------------------------------- administration (programs & accounts)

from academics.models import College, Program  # noqa: E402
from accounts.models import User  # noqa: E402


class CollegeForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = College
        fields = ['code', 'name']

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()


class ProgramForm(StyledMixin, forms.ModelForm):
    class Meta:
        model = Program
        fields = ['college', 'code', 'name', 'section_prefix']
        labels = {'code': 'Program code', 'name': 'Program name', 'section_prefix': 'Section prefix (optional)'}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()
        self.fields['code'].widget.attrs['placeholder'] = 'BSIT'
        self.fields['name'].widget.attrs['placeholder'] = 'Bachelor of Science in Information Technology'
        self.fields['section_prefix'].widget.attrs['placeholder'] = 'IT'
        if self.instance.pk:  # editing: the program's priority rooms (changes each semester / curriculum)
            from academics.models import Room
            rooms = Room.objects.filter(is_active=True).select_related('building', 'in_charge').order_by('code')
            self.fields['priority_rooms'] = forms.ModelMultipleChoiceField(
                queryset=rooms, required=False, widget=forms.CheckboxSelectMultiple,
                initial=list(self.instance.rooms_in_charge.values_list('pk', flat=True)),
                label='Priority rooms',
                help_text='Rooms this program gets first. Auto-schedule puts its classes here before any other room; '
                          'other programs use them only when free. Leave shared rooms (e.g. computer labs used by '
                          'the whole college) unticked. A room can be a priority room of one program only.')
            me = self.instance.pk
            self.fields['priority_rooms'].label_from_instance = lambda r: (
                r.code + (' · lab' if r.is_lab else '')
                + (f' · now {r.in_charge.code}' if r.in_charge_id and r.in_charge_id != me else ''))

    def clean_code(self):
        return self.cleaned_data['code'].strip().upper()

    def clean_section_prefix(self):
        return self.cleaned_data['section_prefix'].strip().upper()

    def save(self, commit=True):
        from django.db import transaction
        program = super().save(commit=commit)
        if commit and 'priority_rooms' in self.fields:
            from academics.models import Room
            picked = self.cleaned_data.get('priority_rooms') or []
            with transaction.atomic():
                Room.objects.filter(in_charge=program).exclude(pk__in=[r.pk for r in picked]).update(in_charge=None)
                Room.objects.filter(pk__in=[r.pk for r in picked]).update(in_charge=program)
        return program


class AccountForm(StyledMixin, forms.ModelForm):
    password = forms.CharField(
        # new-password: stops the browser from filling in the signed-in admin's own saved password here.
        required=False, widget=forms.PasswordInput(render_value=False, attrs={'autocomplete': 'new-password'}),
        help_text='At least 8 characters. Leave blank to keep the current password.')
    # Set by the program search when a suggested program that does not exist yet is picked (a catalog code).
    new_program = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = User
        fields = ['role', 'username', 'full_name', 'signatory_name', 'program', 'college', 'is_active']
        labels = {'program': 'Program (chairs)', 'college': 'College (deans)', 'is_active': 'Can sign in'}
        help_texts = {'username': 'Used to sign in. Letters, digits and @/./+/-/_ only.'}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._style()
        self.fields['username'].widget.attrs.update({'autocomplete': 'off', 'autocapitalize': 'none', 'spellcheck': 'false'})
        self.fields['program'].queryset = Program.objects.select_related('college')
        self.fields['program'].label_from_instance = lambda p: f'{p.code} · {p.college.code}'
        self.fields['college'].label_from_instance = lambda c: c.code + ' — ' + c.name
        if not self.instance.pk:
            self.fields['password'].required = True
            self.fields['password'].help_text = 'At least 8 characters. Give it to the person privately.'

    def clean(self):
        data = super().clean()
        role, program, college = data.get('role'), data.get('program'), data.get('college')
        self._new_program = None
        if role == User.Role.CHAIR and not program and data.get('new_program'):
            from academics import catalog
            entry = catalog.find(data['new_program'])
            existing = Program.objects.filter(code__iexact=data['new_program']).first()
            if existing:
                program = data['program'] = existing
            elif not entry:
                self.add_error('program', 'That program is not in the suggestion list. Add it with "1 · Add program" first.')
            else:
                c = College.objects.filter(code=entry['college']).first()
                if not c:
                    self.add_error('program', f'College {entry["college"]} does not exist yet.')
                else:
                    # Created in save(), together with the account.
                    self._new_program = Program(college=c, code=entry['code'], name=entry['name'],
                                                section_prefix=entry['prefix'])
                    data['college'] = c
        if role == User.Role.CHAIR and self._new_program:
            pass  # brand-new program: it has no chair yet
        elif role == User.Role.CHAIR:
            if not program:
                if 'program' not in self._errors:
                    self.add_error('program', 'A program chair needs a program. Search for it, e.g. "civil".')
            else:
                data['college'] = program.college
                other = User.objects.filter(role=User.Role.CHAIR, program=program, is_active=True).exclude(pk=self.instance.pk)
                # Only when this account newly becomes the program's active chair; a password or name change on an
                # account that already chairs it is never blocked.
                inst = self.instance
                already = (inst.pk and inst.role == User.Role.CHAIR and inst.program_id == program.pk and inst.is_active)
                if data.get('is_active') and not already and other.exists():
                    self.add_error('program', f'{program.code} already has a chair ({other.first().display_name}). '
                                              'Deactivate that account first — one chair per program.')
        elif role == User.Role.DEAN:
            data['program'] = None
            if not college:
                self.add_error('college', 'A dean needs a college.')
        pw = data.get('password')
        if pw and len(pw) < 8:
            self.add_error('password', 'Use at least 8 characters.')
        return data

    def save(self, commit=True):
        from django.db import transaction
        user = super().save(commit=False)
        user.college = self.cleaned_data.get('college')
        user.program = self.cleaned_data.get('program')
        if self.cleaned_data.get('password'):
            user.set_password(self.cleaned_data['password'])
        if commit:
            with transaction.atomic():
                if getattr(self, '_new_program', None):
                    self._new_program.save()
                    user.program = self._new_program
                user.save()
        return user

    @property
    def created_program(self):
        """The program that was created together with this account, if any."""
        p = getattr(self, '_new_program', None)
        return p if p and p.pk else None
