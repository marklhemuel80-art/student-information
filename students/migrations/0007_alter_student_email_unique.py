from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('student', '0006_student_middle_name_email'),
    ]

    operations = [
        # Step 2 (separate migration/transaction): add the unique constraint.
        migrations.AlterField(
            model_name='student',
            name='email',
            field=models.EmailField(max_length=254, null=True, unique=True),
        ),
    ]
