from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0007_achievement_order"),
    ]

    operations = [
        migrations.AlterField(
            model_name="achievement",
            name="order",
            field=models.PositiveIntegerField(default=1, help_text="Lower numbers appear first."),
        ),
    ]
