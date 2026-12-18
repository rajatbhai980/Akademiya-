from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('base', '0029_alter_scholar_photo'),
    ]

    operations = [
        migrations.AddField(
            model_name='quizplan',
            name='order',
            field=models.CharField(default='desc', max_length=4),
        ),
    ]
