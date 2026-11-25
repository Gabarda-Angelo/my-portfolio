from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0008_achievement_order_default"),
    ]

    operations = [
        migrations.AddField(
            model_name="video",
            name="playlist",
            field=models.CharField(blank=True, default="", help_text="Group related videos together, for example Deep Learning or Python.", max_length=100),
        ),
        migrations.AlterModelOptions(
            name="video",
            options={"ordering": ["playlist", "order", "-published_on", "title"]},
        ),
    ]
