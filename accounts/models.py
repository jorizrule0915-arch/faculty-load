from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """A person who signs in: a Program Chair (edits one program) or a Dean (views one college)."""

    class Role(models.TextChoices):
        CHAIR = 'chair', 'Program Chair'
        DEAN = 'dean', 'Dean'
        ADMIN = 'admin', 'System Administrator'

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.CHAIR)
    full_name = models.CharField(max_length=150, blank=True)
    signatory_name = models.CharField(
        max_length=150, blank=True,
        help_text='Name exactly as printed on forms, e.g. "ENGR. LUCILYN C. BORJA, MIT".')
    college = models.ForeignKey('academics.College', null=True, blank=True, on_delete=models.SET_NULL, related_name='users')
    program = models.ForeignKey(
        'academics.Program', null=True, blank=True, on_delete=models.SET_NULL, related_name='chairs',
        help_text='Program this chair manages. Leave blank for deans.')
    tutorial_seen = models.BooleanField(default=False, help_text='Cleared to show the guided tour again on next sign-in.')

    @property
    def is_chair(self):
        return self.role == self.Role.CHAIR

    @property
    def is_dean(self):
        return self.role == self.Role.DEAN

    @property
    def is_system_admin(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    @property
    def display_name(self):
        return self.full_name or self.get_full_name() or self.username

    @property
    def printed_name(self):
        return (self.signatory_name or self.display_name).upper()

    def __str__(self):
        return f'{self.display_name} ({self.get_role_display()})'
