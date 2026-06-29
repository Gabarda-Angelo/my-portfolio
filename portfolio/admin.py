from django.contrib import admin

from .models import (
    Achievement,
    AboutSection,
    BlogPost,
    Certificate,
    ContactMessage,
    ContentMedia,
    Education,
    Experience,
    PersonalInfo,
    Project,
    Reference,
    Resource,
    Skill,
    Training,
    Video,
)


@admin.register(PersonalInfo)
class PersonalInfoAdmin(admin.ModelAdmin):
    list_display = ("full_name", "headline", "email", "is_active", "updated_at")
    list_filter = ("is_active",)


@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_published", "updated_at")
    list_filter = ("is_published",)
    search_fields = ("title", "body")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "is_featured", "order")
    list_filter = ("category", "is_featured")
    search_fields = ("name",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "is_featured", "completed_on", "order")
    list_filter = ("is_featured",)
    search_fields = ("title", "summary", "tech_stack")


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "achievement_type", "date", "is_featured")
    list_filter = ("achievement_type", "is_featured")
    search_fields = ("title", "organization", "description")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "start_date", "end_date", "is_current")
    list_filter = ("is_current",)
    search_fields = ("role", "company", "description")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("degree", "institution", "field_of_study", "end_date")
    search_fields = ("degree", "institution", "field_of_study")


@admin.register(Reference)
class ReferenceAdmin(admin.ModelAdmin):
    list_display = ("name", "title", "company", "is_public")
    list_filter = ("is_public",)
    search_fields = ("name", "title", "company", "testimonial")


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "published_on", "is_published")
    list_filter = ("is_published", "published_on")
    search_fields = ("title", "subtitle", "content")


@admin.register(ContentMedia)
class ContentMediaAdmin(admin.ModelAdmin):
    list_display = ("title", "media_type", "target_label", "order", "is_published")
    list_filter = ("media_type", "is_published")
    search_fields = ("title", "caption", "external_url")


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "resource_type", "category", "status", "is_featured")
    list_filter = ("resource_type", "status", "is_featured")
    search_fields = ("title", "category", "description")


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("title", "published_on", "is_featured")
    list_filter = ("is_featured", "published_on")
    search_fields = ("title", "description", "youtube_url")


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "issued_on", "is_featured")
    list_filter = ("is_featured", "issuer")
    search_fields = ("title", "issuer", "description")


@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "start_date", "end_date", "is_featured")
    list_filter = ("is_featured",)
    search_fields = ("title", "organization", "description")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
