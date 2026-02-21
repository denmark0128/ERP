from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('workforce', '0001_initial'),
    ]

    operations = [
        migrations.RenameModel(
            old_name='Branch',
            new_name='Department',
        ),
        migrations.RenameField(
            model_name='employee',
            old_name='branch',
            new_name='department',
        ),
    ]
