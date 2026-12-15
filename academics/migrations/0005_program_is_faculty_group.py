from django.db import migrations, models


def mark_ge_groups(apps, schema_editor):
    Program = apps.get_model('academics', 'Program')
    Program.objects.filter(code__istartswith='GE-').update(is_faculty_group=True)


class Migration(migrations.Migration):

    dependencies = [
        ('academics', '0004_course_effective_year'),
    ]

    operations = [
        migrations.AddField(
            model_name='program',
            name='is_faculty_group',
            field=models.BooleanField(default=False, help_text='A teaching group, not a degree program (e.g. the CAS GE faculty). It holds teachers and can take requests, but has no students or sections and is left out of program lists and counts.'),
        ),
        migrations.RunPython(mark_ge_groups, migrations.RunPython.noop),
    ]
