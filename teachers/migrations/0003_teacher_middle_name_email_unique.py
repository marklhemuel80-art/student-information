from django.core.validators import MinLengthValidator
from django.db import migrations, models


def blank_email_to_null(apps, schema_editor):
    Teacher = apps.get_model('teachers', 'Teacher')
    Teacher.objects.filter(email='').update(email=None)


class Migration(migrations.Migration):

    dependencies = [
        ('teachers', '0002_alter_teacher_employee_id'),
    ]

    operations = [
        # Existing rows get NULL for middle_name automatically.
        migrations.AddField(
            model_name='teacher',
            name='middle_name',
            field=models.CharField(blank=True, max_length=50, null=True,
                                   validators=[MinLengthValidator(1)]),
        ),
        migrations.AlterField(
            model_name='teacher',
            name='first_name',
            field=models.CharField(max_length=50, validators=[MinLengthValidator(2)]),
        ),
        migrations.AlterField(
            model_name='teacher',
            name='last_name',
            field=models.CharField(max_length=50, validators=[MinLengthValidator(3)]),
        ),
        # Step 1: allow NULL, then turn existing '' into NULL.
        migrations.AlterField(
            model_name='teacher',
            name='email',
            field=models.EmailField(blank=True, max_length=254, null=True),
        ),
        migrations.RunPython(blank_email_to_null, migrations.RunPython.noop),
    ]
