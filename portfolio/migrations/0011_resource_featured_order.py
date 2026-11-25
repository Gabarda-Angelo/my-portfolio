from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0010_resource_order_featured_first"),
    ]

    operations = [
        migrations.AddField(
            model_name="resource",
            name="featured_order",
            field=models.PositiveIntegerField(
                default=1,
                help_text="Controls position in the Featured section when this resource is featured.",
            ),
        ),
        migrations.AlterModelOptions(
            name="resource",
            options={"ordering": ["-is_featured", "featured_order", "order", "resource_type", "category", "title"]},
        ),
    ]
