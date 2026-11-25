from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0009_video_playlist"),
    ]

    operations = [
        migrations.RunSQL(
            sql='UPDATE portfolio_resource SET "order" = 1 WHERE "order" = 0',
            reverse_sql=migrations.RunSQL.noop,
        ),
        migrations.AlterField(
            model_name="resource",
            name="order",
            field=models.PositiveIntegerField(default=1, help_text="Lower numbers appear first, starting at 1."),
        ),
        migrations.AlterModelOptions(
            name="resource",
            options={"ordering": ["-is_featured", "order", "resource_type", "category", "title"]},
        ),
    ]
