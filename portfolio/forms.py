from django import forms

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


class StyledModelForm(forms.ModelForm):
    textarea_rows = 5

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.setdefault("rows", self.textarea_rows)
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"


class PersonalInfoForm(StyledModelForm):
    class Meta:
        model = PersonalInfo
        fields = "__all__"


class AboutSectionForm(StyledModelForm):
    class Meta:
        model = AboutSection
        fields = "__all__"


class SkillForm(StyledModelForm):
    class Meta:
        model = Skill
        fields = "__all__"


class ProjectForm(StyledModelForm):
    class Meta:
        model = Project
        fields = "__all__"
        widgets = {
            "started_on": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "completed_on": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }


class AchievementForm(StyledModelForm):
    class Meta:
        model = Achievement
        fields = "__all__"
        widgets = {"date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}


class ExperienceForm(StyledModelForm):
    class Meta:
        model = Experience
        fields = "__all__"
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "end_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }


class EducationForm(StyledModelForm):
    class Meta:
        model = Education
        fields = "__all__"
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "end_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }


class ReferenceForm(StyledModelForm):
    class Meta:
        model = Reference
        fields = "__all__"


class BlogPostForm(StyledModelForm):
    class Meta:
        model = BlogPost
        fields = "__all__"
        widgets = {"published_on": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}


class ResourceForm(StyledModelForm):
    class Meta:
        model = Resource
        fields = "__all__"
        widgets = {"published_on": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}


class VideoForm(StyledModelForm):
    class Meta:
        model = Video
        fields = "__all__"
        widgets = {"published_on": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}


class CertificateForm(StyledModelForm):
    class Meta:
        model = Certificate
        fields = "__all__"
        widgets = {"issued_on": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}


class TrainingForm(StyledModelForm):
    class Meta:
        model = Training
        fields = "__all__"
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "end_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }


class ContactMessageForm(StyledModelForm):
    class Meta:
        model = ContactMessage
        fields = ("name", "email", "subject", "message")


class ContentMediaForm(StyledModelForm):
    target_fields = (
        "personal_info",
        "about_section",
        "project",
        "achievement",
        "experience",
        "education",
        "blog_post",
        "resource",
        "video",
        "certificate",
        "training",
    )

    class Meta:
        model = ContentMedia
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()
        selected_targets = [field for field in self.target_fields if cleaned_data.get(field)]
        if len(selected_targets) != 1:
            raise forms.ValidationError("Choose exactly one content item to attach this media to.")
        if cleaned_data.get("media_type") == "image" and not (cleaned_data.get("image") or cleaned_data.get("external_url")):
            raise forms.ValidationError("Add an uploaded image or an external image URL.")
        if cleaned_data.get("media_type") == "video" and not cleaned_data.get("external_url"):
            raise forms.ValidationError("Add a video URL for video media.")
        return cleaned_data


class InlineContentMediaForm(StyledModelForm):
    class Meta:
        model = ContentMedia
        fields = ("media_type", "title", "image", "external_url", "caption", "order", "is_published")

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("DELETE"):
            return cleaned_data
        media_type = cleaned_data.get("media_type")
        image = cleaned_data.get("image")
        external_url = cleaned_data.get("external_url")
        if media_type == "image" and not (image or external_url):
            raise forms.ValidationError("Add an uploaded image or an external image URL.")
        if media_type == "video" and not external_url:
            raise forms.ValidationError("Add a YouTube or video URL.")
        return cleaned_data
