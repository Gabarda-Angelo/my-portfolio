from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0011_resource_featured_order"),
    ]

    operations = [
        migrations.AddField(
            model_name="aboutsection",
            name="subtitle",
            field=models.CharField(
                blank=True,
                help_text="Optional short hint displayed below the About post title.",
                max_length=220,
            ),
        ),
    ]
