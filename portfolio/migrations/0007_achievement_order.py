from django.db import migrations, models


def initialize_achievement_order(apps, schema_editor):
    Achievement = apps.get_model("portfolio", "Achievement")
    database = schema_editor.connection.alias
    achievements = Achievement.objects.using(database).order_by("-date", "title", "pk")
    for position, achievement in enumerate(achievements.iterator(), start=1):
        Achievement.objects.using(database).filter(pk=achievement.pk).update(order=position)


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0006_unify_certificates_with_achievements"),
    ]

    operations = [
        migrations.AddField(
            model_name="achievement",
            name="order",
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.RunPython(initialize_achievement_order, migrations.RunPython.noop),
        migrations.AlterModelOptions(
            name="achievement",
            options={"ordering": ["order", "-date", "title"]},
        ),
    ]
