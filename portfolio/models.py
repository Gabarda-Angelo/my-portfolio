from django.db import models
from django.urls import reverse


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class PersonalInfo(TimeStampedModel):
    full_name = models.CharField(max_length=120)
    headline = models.CharField(
        max_length=180,
        help_text="Example: Deep Learning Engineer specializing in computer vision and NLP.",
    )
    sidebar_tagline = models.CharField(max_length=160, blank=True, default="", help_text="Short intro for the sidebar.")
    location = models.CharField(max_length=120, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    summary = models.TextField()
    about_title = models.CharField(max_length=160, blank=True, default="Career Objectives")
    career_objective = models.TextField(blank=True, default="")
    profile_photo = models.ImageField(upload_to="profile/", blank=True)
    about_photo = models.ImageField(upload_to="profile/", blank=True, default="")
    resume = models.FileField(upload_to="resume/", blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True, default="")
    youtube_url = models.URLField(blank=True, default="")
    portfolio_url = models.URLField(blank=True)
    kaggle_url = models.URLField(blank=True)
    google_scholar_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "personal information"
        verbose_name_plural = "personal information"

    def __str__(self):
        return self.full_name

    def get_absolute_url(self):
        return reverse("dashboard:personalinfo_list")


class AboutSection(TimeStampedModel):
    title = models.CharField(max_length=160)
    body = models.TextField()
    image = models.ImageField(upload_to="about/", blank=True)
    link_label = models.CharField(max_length=80, blank=True)
    link_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("dashboard:aboutsection_list")


class Skill(TimeStampedModel):
    CATEGORY_CHOICES = [
        ("ml", "Machine Learning"),
        ("dl", "Deep Learning"),
        ("data", "Data Engineering"),
        ("software", "Software Engineering"),
        ("cloud", "Cloud and MLOps"),
        ("tooling", "Tools"),
    ]

    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.PositiveSmallIntegerField(default=80)
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("dashboard:skill_list")


class Project(TimeStampedModel):
    title = models.CharField(max_length=160)
    subtitle = models.CharField(max_length=220, blank=True)
    summary = models.TextField()
    problem = models.TextField(blank=True)
    solution = models.TextField(blank=True)
    impact = models.TextField(blank=True, help_text="Mention measurable outcomes when possible.")
    tech_stack = models.CharField(max_length=260, blank=True)
    repo_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    paper_url = models.URLField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True)
    started_on = models.DateField(null=True, blank=True)
    completed_on = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-completed_on", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("dashboard:project_list")


class Achievement(TimeStampedModel):
    ACHIEVEMENT_TYPES = [
        ("award", "Award"),
        ("certification", "Certification"),
        ("publication", "Publication"),
        ("talk", "Talk"),
        ("competition", "Competition"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=180)
    organization = models.CharField(max_length=160, blank=True)
    achievement_type = models.CharField(max_length=20, choices=ACHIEVEMENT_TYPES, default="other")
    description = models.TextField(blank=True)
    date = models.DateField(null=True, blank=True)
    credential_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-date", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("dashboard:achievement_list")


class Experience(TimeStampedModel):
    role = models.CharField(max_length=160)
    company = models.CharField(max_length=160)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    highlights = models.TextField(blank=True, help_text="Use one highlight per line.")

    class Meta:
        ordering = ["-start_date", "company"]

    def __str__(self):
        return f"{self.role} at {self.company}"

    def get_absolute_url(self):
        return reverse("dashboard:experience_list")


class Education(TimeStampedModel):
    institution = models.CharField(max_length=180)
    degree = models.CharField(max_length=180)
    field_of_study = models.CharField(max_length=160, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["-end_date", "institution"]

    def __str__(self):
        return f"{self.degree} - {self.institution}"

    def get_absolute_url(self):
        return reverse("dashboard:education_list")


class Reference(TimeStampedModel):
    name = models.CharField(max_length=140)
    title = models.CharField(max_length=160, blank=True)
    company = models.CharField(max_length=160, blank=True)
    relationship = models.CharField(max_length=160, blank=True)
    email = models.EmailField(blank=True)
    linkedin_url = models.URLField(blank=True)
    testimonial = models.TextField(blank=True)
    is_public = models.BooleanField(default=False)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("dashboard:reference_list")


class BlogPost(TimeStampedModel):
    title = models.CharField(max_length=180)
    subtitle = models.CharField(max_length=220, blank=True)
    author = models.CharField(max_length=120, blank=True)
    cover_image = models.ImageField(upload_to="blog/", blank=True)
    image_url = models.URLField(blank=True)
    content = models.TextField()
    published_on = models.DateField(null=True, blank=True)
    is_published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-published_on", "order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("dashboard:blogpost_list")


class Resource(TimeStampedModel):
    RESOURCE_TYPES = [
        ("book", "Book"),
        ("paper", "Research Paper"),
        ("article", "Article"),
        ("tool", "Tool"),
        ("course", "Course"),
        ("dataset", "Dataset"),
        ("link", "Useful Link"),
        ("reference", "Reference"),
    ]
    STATUS_CHOICES = [
        ("read", "Have read"),
        ("implemented", "Have implemented"),
        ("reading", "Reading / Want to read"),
        ("recommended", "Recommended"),
    ]

    title = models.CharField(max_length=180)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES, default="link")
    category = models.CharField(max_length=120, blank=True, help_text="Example: NLP, Computer Vision, MLOps.")
    description = models.TextField(blank=True)
    url = models.URLField(blank=True)
    image = models.ImageField(upload_to="resources/", blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="recommended")
    published_on = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["resource_type", "category", "order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("dashboard:resource_list")


class Video(TimeStampedModel):
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    youtube_url = models.URLField()
    thumbnail = models.ImageField(upload_to="videos/", blank=True)
    published_on = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-published_on", "title"]

    def __str__(self):
        return self.title

    @property
    def embed_url(self):
        if "youtu.be/" in self.youtube_url:
            video_id = self.youtube_url.rstrip("/").split("/")[-1]
            return f"https://www.youtube.com/embed/{video_id}"
        if "watch?v=" in self.youtube_url:
            video_id = self.youtube_url.split("watch?v=", 1)[1].split("&", 1)[0]
            return f"https://www.youtube.com/embed/{video_id}"
        return self.youtube_url

    def get_absolute_url(self):
        return reverse("dashboard:video_list")


class Certificate(TimeStampedModel):
    title = models.CharField(max_length=180)
    issuer = models.CharField(max_length=160, blank=True)
    description = models.TextField(blank=True)
    issued_on = models.DateField(null=True, blank=True)
    credential_url = models.URLField(blank=True)
    certificate_file = models.FileField(upload_to="certificates/", blank=True)
    image = models.ImageField(upload_to="certificates/", blank=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-issued_on", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("dashboard:certificate_list")


class Training(TimeStampedModel):
    title = models.CharField(max_length=180)
    organization = models.CharField(max_length=180)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    certificate_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-start_date", "title"]

    def __str__(self):
        return f"{self.title} - {self.organization}"

    def get_absolute_url(self):
        return reverse("dashboard:training_list")


class ContactMessage(TimeStampedModel):
    name = models.CharField(max_length=140)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"

    def get_absolute_url(self):
        return reverse("dashboard:contactmessage_list")
