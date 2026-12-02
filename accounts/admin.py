from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class AppUserAdmin(UserAdmin):
    list_display = ('username', 'full_name', 'role', 'college', 'program', 'is_active')
    list_filter = ('role', 'college', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Scheduling access', {'fields': ('role', 'full_name', 'signatory_name', 'college', 'program', 'tutorial_seen')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Scheduling access', {'fields': ('role', 'full_name', 'signatory_name', 'college', 'program')}),
    )
