from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('academics', '0005_program_is_faculty_group'),
    ]

    operations = [
        migrations.AddField(
            model_name='course',
            name='sort_order',
            field=models.PositiveSmallIntegerField(default=0, help_text='Position within its semester, as printed in the prospectus (0 = sort by code).'),
        ),
        migrations.AlterModelOptions(
            name='course',
            options={'ordering': ['program__code', 'year_level', 'semester', 'sort_order', 'code']},
        ),
    ]
