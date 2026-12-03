from django.core.validators import MinLengthValidator
from django.db import migrations, models


def blank_email_to_null(apps, schema_editor):
    Student = apps.get_model('student', 'Student')
    Student.objects.filter(email='').update(email=None)


class Migration(migrations.Migration):

    dependencies = [
        ('student', '0005_alter_student_student_id'),
    ]

    operations = [
        # Existing rows get NULL for middle_name automatically.
        migrations.AddField(
            model_name='student',
            name='middle_name',
            field=models.CharField(blank=True, max_length=100, null=True,
                                   validators=[MinLengthValidator(1)]),
        ),
        migrations.AlterField(
            model_name='student',
            name='first_name',
            field=models.CharField(max_length=100, validators=[MinLengthValidator(2)]),
        ),
        migrations.AlterField(
            model_name='student',
            name='last_name',
            field=models.CharField(max_length=100, validators=[MinLengthValidator(3)]),
        ),
        # Step 1: allow NULL, then turn existing '' into NULL.
        migrations.AlterField(
            model_name='student',
            name='email',
            field=models.EmailField(max_length=254, null=True),
        ),
        migrations.RunPython(blank_email_to_null, migrations.RunPython.noop),
    ]
