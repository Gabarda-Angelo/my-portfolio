from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0003_aboutsection"),
    ]

    operations = [
        migrations.CreateModel(
            name="ContentMedia",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("media_type", models.CharField(choices=[("image", "Image"), ("video", "Video")], default="image", max_length=10)),
                ("title", models.CharField(blank=True, max_length=160)),
                ("image", models.ImageField(blank=True, upload_to="content-media/")),
                ("external_url", models.URLField(blank=True, help_text="Use for external images, YouTube links, or video URLs.")),
                ("caption", models.TextField(blank=True)),
                ("order", models.PositiveIntegerField(default=0)),
                ("is_published", models.BooleanField(default=True)),
                ("about_section", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.aboutsection")),
                ("achievement", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.achievement")),
                ("blog_post", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.blogpost")),
                ("certificate", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.certificate")),
                ("education", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.education")),
                ("experience", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.experience")),
                ("personal_info", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.personalinfo")),
                ("project", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.project")),
                ("resource", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.resource")),
                ("training", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.training")),
                ("video", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="media_items", to="portfolio.video")),
            ],
            options={"ordering": ["order", "title"]},
        ),
    ]
