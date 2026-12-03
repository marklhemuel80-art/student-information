from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('student', '0002_student_address'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='year_level',
            field=models.IntegerField(default=1),
        ),
    ]
