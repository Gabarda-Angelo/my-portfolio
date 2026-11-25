from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0004_contentmedia"),
    ]

    operations = [
        migrations.AlterField(
            model_name="project",
            name="repo_url",
            field=models.URLField(blank=True, max_length=2048),
        ),
    ]
