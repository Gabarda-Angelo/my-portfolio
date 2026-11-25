from urllib.parse import parse_qs, urlparse

from django.db import models
from django.urls import reverse


def youtube_embed_url(url):
    if not url:
        return ""
    parsed = urlparse(url)
    host = parsed.netloc.lower().replace("www.", "")
    path_parts = [part for part in parsed.path.split("/") if part]
    video_id = ""

    if host == "youtu.be" and path_parts:
        video_id = path_parts[0]
    elif "youtube.com" in host:
        if parsed.path == "/watch":
            video_id = parse_qs(parsed.query).get("v", [""])[0]
        elif len(path_parts) >= 2 and path_parts[0] in {"embed", "shorts"}:
            video_id = path_parts[1]

    if video_id:
        return f"https://www.youtube.com/embed/{video_id}?rel=0"
    return url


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
    introduction = models.TextField(blank=True, default="", help_text="Your introduction shown on the About page.")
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
    subtitle = models.CharField(
        max_length=220,
        blank=True,
        help_text="Optional short hint displayed below the About post title.",
    )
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
    subtitle = models.CharField(max_length=800, blank=True)
    summary = models.TextField()
    problem = models.TextField(blank=True)
    solution = models.TextField(blank=True)
    impact = models.TextField(blank=True, help_text="Mention measurable outcomes when possible.")
    tech_stack = models.CharField(max_length=1000, blank=True)
    repo_url = models.URLField(blank=True, max_length=2048)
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
        return reverse("project_detail", args=[self.pk])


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
    certificate_file = models.FileField(upload_to="certificates/", blank=True)
    image = models.ImageField(upload_to="certificates/", blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=1, help_text="Lower numbers appear first.")

    class Meta:
        ordering = ["order", "-date", "title"]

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
    order = models.PositiveIntegerField(default=1, help_text="Lower numbers appear first, starting at 1.")
    featured_order = models.PositiveIntegerField(
        default=1,
        help_text="Controls position in the Featured section when this resource is featured.",
    )

    class Meta:
        ordering = ["-is_featured", "featured_order", "order", "resource_type", "category", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("dashboard:resource_list")


class Video(TimeStampedModel):
    title = models.CharField(max_length=180)
    playlist = models.CharField(max_length=100, blank=True, default="", help_text="Group related videos together, for example Deep Learning or Python.")
    description = models.TextField(blank=True)
    youtube_url = models.URLField()
    thumbnail = models.ImageField(upload_to="videos/", blank=True)
    published_on = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["playlist", "order", "-published_on", "title"]

    def __str__(self):
        return self.title

    @property
    def embed_url(self):
        return youtube_embed_url(self.youtube_url)

    @property
    def thumbnail_url(self):
        if self.thumbnail:
            return self.thumbnail.url
        if "youtube.com/embed/" not in self.embed_url:
            return ""
        video_id = self.embed_url.rsplit("/", 1)[-1].split("?", 1)[0]
        return f"https://img.youtube.com/vi/{video_id}/mqdefault.jpg" if video_id else ""

    def get_absolute_url(self):
        return reverse("dashboard:video_list")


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


class ContentMedia(TimeStampedModel):
    MEDIA_TYPES = [
        ("image", "Image"),
        ("video", "Video"),
    ]

    personal_info = models.ForeignKey(PersonalInfo, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    about_section = models.ForeignKey(AboutSection, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    experience = models.ForeignKey(Experience, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    education = models.ForeignKey(Education, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    blog_post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    training = models.ForeignKey(Training, on_delete=models.CASCADE, related_name="media_items", null=True, blank=True)
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPES, default="image")
    title = models.CharField(max_length=160, blank=True)
    image = models.ImageField(upload_to="content-media/", blank=True)
    external_url = models.URLField(blank=True, help_text="Use for external images, YouTube links, or video URLs.")
    caption = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title or f"{self.get_media_type_display()} for {self.target_label}"

    @property
    def target_label(self):
        for field_name in (
            "personal_info",
            "about_section",
            "project",
            "achievement",
            "experience",
            "education",
            "blog_post",
            "resource",
            "video",
            "training",
        ):
            target = getattr(self, field_name)
            if target:
                return str(target)
        return "Unassigned"

    @property
    def embed_url(self):
        if self.media_type != "video" or not self.external_url:
            return ""
        return youtube_embed_url(self.external_url)

    def get_absolute_url(self):
        return reverse("dashboard:contentmedia_list")
