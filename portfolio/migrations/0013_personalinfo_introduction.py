from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0012_aboutsection_subtitle"),
    ]

    operations = [
        migrations.AddField(
            model_name="personalinfo",
            name="introduction",
            field=models.TextField(
                blank=True,
                default="",
                help_text="Your introduction shown on the About page.",
            ),
        ),
    ]
