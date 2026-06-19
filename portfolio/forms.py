from django import forms

from .models import (
    Achievement,
    AboutSection,
    BlogPost,
    Certificate,
    ContactMessage,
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
