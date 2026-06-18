from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="personalinfo",
            name="about_photo",
            field=models.ImageField(blank=True, default="", upload_to="profile/"),
        ),
        migrations.AddField(
            model_name="personalinfo",
            name="about_title",
            field=models.CharField(blank=True, default="Career Objectives", max_length=160),
        ),
        migrations.AddField(
            model_name="personalinfo",
            name="career_objective",
            field=models.TextField(blank=True, default=""),
        ),
        migrations.AddField(
            model_name="personalinfo",
            name="sidebar_tagline",
            field=models.CharField(blank=True, default="", help_text="Short intro for the sidebar.", max_length=160),
        ),
        migrations.AddField(
            model_name="personalinfo",
            name="twitter_url",
            field=models.URLField(blank=True, default=""),
        ),
        migrations.AddField(
            model_name="personalinfo",
            name="youtube_url",
            field=models.URLField(blank=True, default=""),
        ),
        migrations.CreateModel(
            name="BlogPost",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                ("subtitle", models.CharField(blank=True, max_length=220)),
                ("author", models.CharField(blank=True, max_length=120)),
                ("cover_image", models.ImageField(blank=True, upload_to="blog/")),
                ("image_url", models.URLField(blank=True)),
                ("content", models.TextField()),
                ("published_on", models.DateField(blank=True, null=True)),
                ("is_published", models.BooleanField(default=True)),
                ("order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["-published_on", "order", "title"]},
        ),
        migrations.CreateModel(
            name="Certificate",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                ("issuer", models.CharField(blank=True, max_length=160)),
                ("description", models.TextField(blank=True)),
                ("issued_on", models.DateField(blank=True, null=True)),
                ("credential_url", models.URLField(blank=True)),
                ("certificate_file", models.FileField(blank=True, upload_to="certificates/")),
                ("image", models.ImageField(blank=True, upload_to="certificates/")),
                ("is_featured", models.BooleanField(default=False)),
            ],
            options={"ordering": ["-issued_on", "title"]},
        ),
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("name", models.CharField(max_length=140)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(max_length=180)),
                ("message", models.TextField()),
                ("is_read", models.BooleanField(default=False)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Resource",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                (
                    "resource_type",
                    models.CharField(
                        choices=[
                            ("book", "Book"),
                            ("paper", "Research Paper"),
                            ("article", "Article"),
                            ("tool", "Tool"),
                            ("course", "Course"),
                            ("dataset", "Dataset"),
                            ("link", "Useful Link"),
                            ("reference", "Reference"),
                        ],
                        default="link",
                        max_length=20,
                    ),
                ),
                ("category", models.CharField(blank=True, help_text="Example: NLP, Computer Vision, MLOps.", max_length=120)),
                ("description", models.TextField(blank=True)),
                ("url", models.URLField(blank=True)),
                ("image", models.ImageField(blank=True, upload_to="resources/")),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("read", "Have read"),
                            ("implemented", "Have implemented"),
                            ("reading", "Reading / Want to read"),
                            ("recommended", "Recommended"),
                        ],
                        default="recommended",
                        max_length=20,
                    ),
                ),
                ("published_on", models.DateField(blank=True, null=True)),
                ("is_featured", models.BooleanField(default=False)),
                ("order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["resource_type", "category", "order", "title"]},
        ),
        migrations.CreateModel(
            name="Training",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                ("organization", models.CharField(max_length=180)),
                ("location", models.CharField(blank=True, max_length=120)),
                ("start_date", models.DateField(blank=True, null=True)),
                ("end_date", models.DateField(blank=True, null=True)),
                ("description", models.TextField(blank=True)),
                ("certificate_url", models.URLField(blank=True)),
                ("is_featured", models.BooleanField(default=False)),
            ],
            options={"ordering": ["-start_date", "title"]},
        ),
        migrations.CreateModel(
            name="Video",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=180)),
                ("description", models.TextField(blank=True)),
                ("youtube_url", models.URLField()),
                ("thumbnail", models.ImageField(blank=True, upload_to="videos/")),
                ("published_on", models.DateField(blank=True, null=True)),
                ("is_featured", models.BooleanField(default=False)),
                ("order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["order", "-published_on", "title"]},
        ),
    ]
