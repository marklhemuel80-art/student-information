from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('student', '0004_match_module8_model'),
    ]

    operations = [
        migrations.AlterField(
            model_name='student',
            name='student_id',
            field=models.CharField(blank=True, max_length=20, unique=True),
        ),
    ]
