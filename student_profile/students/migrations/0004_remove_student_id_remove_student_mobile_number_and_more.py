
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0003_remove_student_roll_number_student_mobile_number_and_more'),
    ]

    operations = [
        migrations.RenameField(
            model_name='student',
            old_name='mobile_number',
            new_name='mobile',
        ),
        migrations.AlterField(
            model_name='student',
            name='mobile',
            field=models.CharField(
                blank=True,
                default='',
                max_length=15
            ),
        ),
        migrations.AlterField(
            model_name='student',
            name='profile_image',
            field=models.ImageField(
                blank=True,
                null=True,
                upload_to='student_images/'
            ),
        ),
    ]
