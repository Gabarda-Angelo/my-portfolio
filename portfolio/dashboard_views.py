from dataclasses import dataclass

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.forms import inlineformset_factory
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from .forms import (
    AchievementForm,
    AboutSectionForm,
    BlogPostForm,
    CertificateForm,
    ContactMessageForm,
    ContentMediaForm,
    EducationForm,
    ExperienceForm,
    InlineContentMediaForm,
    PersonalInfoForm,
    ProjectForm,
    ReferenceForm,
    ResourceForm,
    SkillForm,
    TrainingForm,
    VideoForm,
)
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


@dataclass(frozen=True)
class Section:
    label: str
    list_url: str
    create_url: str
    model: type


SECTIONS = [
    Section("Personal Info", "dashboard:personalinfo_list", "dashboard:personalinfo_create", PersonalInfo),
    Section("About Sections", "dashboard:aboutsection_list", "dashboard:aboutsection_create", AboutSection),
    Section("Skills", "dashboard:skill_list", "dashboard:skill_create", Skill),
    Section("Projects", "dashboard:project_list", "dashboard:project_create", Project),
    Section("Achievements", "dashboard:achievement_list", "dashboard:achievement_create", Achievement),
    Section("Experience", "dashboard:experience_list", "dashboard:experience_create", Experience),
    Section("Education", "dashboard:education_list", "dashboard:education_create", Education),
    Section("On the Job Training", "dashboard:training_list", "dashboard:training_create", Training),
    Section("Blog Posts", "dashboard:blogpost_list", "dashboard:blogpost_create", BlogPost),
    Section("Content Media", "dashboard:contentmedia_list", "dashboard:contentmedia_create", ContentMedia),
    Section("Resources", "dashboard:resource_list", "dashboard:resource_create", Resource),
    Section("Videos", "dashboard:video_list", "dashboard:video_create", Video),
    Section("Certificates", "dashboard:certificate_list", "dashboard:certificate_create", Certificate),
    Section("References", "dashboard:reference_list", "dashboard:reference_create", Reference),
    Section("Contact Messages", "dashboard:contactmessage_list", "dashboard:contactmessage_create", ContactMessage),
]


class DashboardMixin(LoginRequiredMixin):
    login_url = reverse_lazy("login")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["sections"] = SECTIONS
        return context


class DashboardHomeView(DashboardMixin, TemplateView):
    template_name = "dashboard/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["stats"] = [
            {"label": section.label, "count": section.model.objects.count(), "url": section.list_url}
            for section in SECTIONS
        ]
        context["recent_projects"] = Project.objects.order_by("-updated_at")[:5]
        context["recent_achievements"] = Achievement.objects.order_by("-updated_at")[:5]
        context["recent_messages"] = ContactMessage.objects.order_by("-created_at")[:5]
        return context


class PortfolioListView(DashboardMixin, ListView):
    template_name = "dashboard/object_list.html"
    paginate_by = 25
    title = ""
    create_url_name = ""
    update_url_name = ""
    delete_url_name = ""
    columns = ()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "title": self.title,
                "create_url_name": self.create_url_name,
                "update_url_name": self.update_url_name,
                "delete_url_name": self.delete_url_name,
                "columns": self.columns,
            }
        )
        return context


class PortfolioFormMixin(DashboardMixin):
    template_name = "dashboard/object_form.html"
    title = ""
    success_message = "Saved successfully."
    media_parent_field = None
    media_extra_forms = 2

    def has_inline_media(self):
        return bool(self.media_parent_field)

    def get_media_formset_class(self):
        return inlineformset_factory(
            self.model,
            ContentMedia,
            form=InlineContentMediaForm,
            fk_name=self.media_parent_field,
            extra=self.media_extra_forms,
            can_delete=True,
        )

    def get_media_formset(self, instance=None):
        formset_class = self.get_media_formset_class()
        if self.request.method == "POST":
            return formset_class(
                self.request.POST,
                self.request.FILES,
                instance=instance,
                prefix="media",
            )
        return formset_class(instance=instance, prefix="media")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = self.title
        if self.has_inline_media():
            context["media_formset"] = getattr(
                self,
                "media_formset",
                self.get_media_formset(instance=getattr(self, "object", None)),
            )
        return context

    def form_valid(self, form):
        if self.has_inline_media():
            self.object = form.save(commit=False)
            self.media_formset = self.get_media_formset(instance=self.object)
            if self.media_formset.is_valid():
                self.object.save()
                if hasattr(form, "save_m2m"):
                    form.save_m2m()
                self.media_formset.instance = self.object
                self.media_formset.save()
                messages.success(self.request, self.success_message)
                return HttpResponseRedirect(self.get_success_url())
            return self.form_invalid(form)
        messages.success(self.request, self.success_message)
        return super().form_valid(form)


class PortfolioDeleteMixin(DashboardMixin, DeleteView):
    template_name = "dashboard/object_confirm_delete.html"
    title = ""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = self.title
        return context

    def form_valid(self, form):
        messages.success(self.request, "Deleted successfully.")
        return super().form_valid(form)


class PersonalInfoListView(PortfolioListView):
    model = PersonalInfo
    title = "Personal Info"
    create_url_name = "dashboard:personalinfo_create"
    update_url_name = "dashboard:personalinfo_update"
    delete_url_name = "dashboard:personalinfo_delete"
    columns = ("headline", "email", "is_active")


class PersonalInfoCreateView(PortfolioFormMixin, CreateView):
    model = PersonalInfo
    form_class = PersonalInfoForm
    title = "Add Personal Info"
    media_parent_field = "personal_info"


class PersonalInfoUpdateView(PortfolioFormMixin, UpdateView):
    model = PersonalInfo
    form_class = PersonalInfoForm
    title = "Edit Personal Info"
    media_parent_field = "personal_info"


class PersonalInfoDeleteView(PortfolioDeleteMixin):
    model = PersonalInfo
    success_url = reverse_lazy("dashboard:personalinfo_list")
    title = "Delete Personal Info"


class AboutSectionListView(PortfolioListView):
    model = AboutSection
    title = "About Sections"
    create_url_name = "dashboard:aboutsection_create"
    update_url_name = "dashboard:aboutsection_update"
    delete_url_name = "dashboard:aboutsection_delete"
    columns = ("order", "is_published", "updated_at")


class AboutSectionCreateView(PortfolioFormMixin, CreateView):
    model = AboutSection
    form_class = AboutSectionForm
    title = "Add About Section"
    media_parent_field = "about_section"


class AboutSectionUpdateView(PortfolioFormMixin, UpdateView):
    model = AboutSection
    form_class = AboutSectionForm
    title = "Edit About Section"
    media_parent_field = "about_section"


class AboutSectionDeleteView(PortfolioDeleteMixin):
    model = AboutSection
    success_url = reverse_lazy("dashboard:aboutsection_list")
    title = "Delete About Section"


class SkillListView(PortfolioListView):
    model = Skill
    title = "Skills"
    create_url_name = "dashboard:skill_create"
    update_url_name = "dashboard:skill_update"
    delete_url_name = "dashboard:skill_delete"
    columns = ("category", "proficiency", "is_featured")


class SkillCreateView(PortfolioFormMixin, CreateView):
    model = Skill
    form_class = SkillForm
    title = "Add Skill"


class SkillUpdateView(PortfolioFormMixin, UpdateView):
    model = Skill
    form_class = SkillForm
    title = "Edit Skill"


class SkillDeleteView(PortfolioDeleteMixin):
    model = Skill
    success_url = reverse_lazy("dashboard:skill_list")
    title = "Delete Skill"


class ProjectListView(PortfolioListView):
    model = Project
    title = "Projects"
    create_url_name = "dashboard:project_create"
    update_url_name = "dashboard:project_update"
    delete_url_name = "dashboard:project_delete"
    columns = ("subtitle", "tech_stack", "is_featured")


class ProjectCreateView(PortfolioFormMixin, CreateView):
    model = Project
    form_class = ProjectForm
    title = "Add Project"
    media_parent_field = "project"


class ProjectUpdateView(PortfolioFormMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    title = "Edit Project"
    media_parent_field = "project"


class ProjectDeleteView(PortfolioDeleteMixin):
    model = Project
    success_url = reverse_lazy("dashboard:project_list")
    title = "Delete Project"


class AchievementListView(PortfolioListView):
    model = Achievement
    title = "Achievements"
    create_url_name = "dashboard:achievement_create"
    update_url_name = "dashboard:achievement_update"
    delete_url_name = "dashboard:achievement_delete"
    columns = ("organization", "achievement_type", "date", "is_featured")


class AchievementCreateView(PortfolioFormMixin, CreateView):
    model = Achievement
    form_class = AchievementForm
    title = "Add Achievement"
    media_parent_field = "achievement"


class AchievementUpdateView(PortfolioFormMixin, UpdateView):
    model = Achievement
    form_class = AchievementForm
    title = "Edit Achievement"
    media_parent_field = "achievement"


class AchievementDeleteView(PortfolioDeleteMixin):
    model = Achievement
    success_url = reverse_lazy("dashboard:achievement_list")
    title = "Delete Achievement"


class ExperienceListView(PortfolioListView):
    model = Experience
    title = "Experience"
    create_url_name = "dashboard:experience_create"
    update_url_name = "dashboard:experience_update"
    delete_url_name = "dashboard:experience_delete"
    columns = ("company", "start_date", "end_date", "is_current")


class ExperienceCreateView(PortfolioFormMixin, CreateView):
    model = Experience
    form_class = ExperienceForm
    title = "Add Experience"
    media_parent_field = "experience"


class ExperienceUpdateView(PortfolioFormMixin, UpdateView):
    model = Experience
    form_class = ExperienceForm
    title = "Edit Experience"
    media_parent_field = "experience"


class ExperienceDeleteView(PortfolioDeleteMixin):
    model = Experience
    success_url = reverse_lazy("dashboard:experience_list")
    title = "Delete Experience"


class EducationListView(PortfolioListView):
    model = Education
    title = "Education"
    create_url_name = "dashboard:education_create"
    update_url_name = "dashboard:education_update"
    delete_url_name = "dashboard:education_delete"
    columns = ("institution", "field_of_study", "end_date")


class EducationCreateView(PortfolioFormMixin, CreateView):
    model = Education
    form_class = EducationForm
    title = "Add Education"
    media_parent_field = "education"


class EducationUpdateView(PortfolioFormMixin, UpdateView):
    model = Education
    form_class = EducationForm
    title = "Edit Education"
    media_parent_field = "education"


class EducationDeleteView(PortfolioDeleteMixin):
    model = Education
    success_url = reverse_lazy("dashboard:education_list")
    title = "Delete Education"


class ReferenceListView(PortfolioListView):
    model = Reference
    title = "References"
    create_url_name = "dashboard:reference_create"
    update_url_name = "dashboard:reference_update"
    delete_url_name = "dashboard:reference_delete"
    columns = ("title", "company", "relationship", "is_public")


class ReferenceCreateView(PortfolioFormMixin, CreateView):
    model = Reference
    form_class = ReferenceForm
    title = "Add Reference"


class ReferenceUpdateView(PortfolioFormMixin, UpdateView):
    model = Reference
    form_class = ReferenceForm
    title = "Edit Reference"


class ReferenceDeleteView(PortfolioDeleteMixin):
    model = Reference
    success_url = reverse_lazy("dashboard:reference_list")
    title = "Delete Reference"


class BlogPostListView(PortfolioListView):
    model = BlogPost
    title = "Blog Posts"
    create_url_name = "dashboard:blogpost_create"
    update_url_name = "dashboard:blogpost_update"
    delete_url_name = "dashboard:blogpost_delete"
    columns = ("subtitle", "author", "published_on", "is_published")


class BlogPostCreateView(PortfolioFormMixin, CreateView):
    model = BlogPost
    form_class = BlogPostForm
    title = "Add Blog Post"
    media_parent_field = "blog_post"


class BlogPostUpdateView(PortfolioFormMixin, UpdateView):
    model = BlogPost
    form_class = BlogPostForm
    title = "Edit Blog Post"
    media_parent_field = "blog_post"


class BlogPostDeleteView(PortfolioDeleteMixin):
    model = BlogPost
    success_url = reverse_lazy("dashboard:blogpost_list")
    title = "Delete Blog Post"


class ContentMediaListView(PortfolioListView):
    model = ContentMedia
    title = "Content Media"
    create_url_name = "dashboard:contentmedia_create"
    update_url_name = "dashboard:contentmedia_update"
    delete_url_name = "dashboard:contentmedia_delete"
    columns = ("media_type", "target_label", "order", "is_published")


class ContentMediaCreateView(PortfolioFormMixin, CreateView):
    model = ContentMedia
    form_class = ContentMediaForm
    title = "Add Content Media"


class ContentMediaUpdateView(PortfolioFormMixin, UpdateView):
    model = ContentMedia
    form_class = ContentMediaForm
    title = "Edit Content Media"


class ContentMediaDeleteView(PortfolioDeleteMixin):
    model = ContentMedia
    success_url = reverse_lazy("dashboard:contentmedia_list")
    title = "Delete Content Media"


class ResourceListView(PortfolioListView):
    model = Resource
    title = "Resources"
    create_url_name = "dashboard:resource_create"
    update_url_name = "dashboard:resource_update"
    delete_url_name = "dashboard:resource_delete"
    columns = ("resource_type", "category", "status", "is_featured")


class ResourceCreateView(PortfolioFormMixin, CreateView):
    model = Resource
    form_class = ResourceForm
    title = "Add Resource"
    media_parent_field = "resource"


class ResourceUpdateView(PortfolioFormMixin, UpdateView):
    model = Resource
    form_class = ResourceForm
    title = "Edit Resource"
    media_parent_field = "resource"


class ResourceDeleteView(PortfolioDeleteMixin):
    model = Resource
    success_url = reverse_lazy("dashboard:resource_list")
    title = "Delete Resource"


class VideoListView(PortfolioListView):
    model = Video
    title = "Videos"
    create_url_name = "dashboard:video_create"
    update_url_name = "dashboard:video_update"
    delete_url_name = "dashboard:video_delete"
    columns = ("youtube_url", "published_on", "is_featured")


class VideoCreateView(PortfolioFormMixin, CreateView):
    model = Video
    form_class = VideoForm
    title = "Add Video"
    media_parent_field = "video"


class VideoUpdateView(PortfolioFormMixin, UpdateView):
    model = Video
    form_class = VideoForm
    title = "Edit Video"
    media_parent_field = "video"


class VideoDeleteView(PortfolioDeleteMixin):
    model = Video
    success_url = reverse_lazy("dashboard:video_list")
    title = "Delete Video"


class CertificateListView(PortfolioListView):
    model = Certificate
    title = "Certificates"
    create_url_name = "dashboard:certificate_create"
    update_url_name = "dashboard:certificate_update"
    delete_url_name = "dashboard:certificate_delete"
    columns = ("issuer", "issued_on", "credential_url", "is_featured")


class CertificateCreateView(PortfolioFormMixin, CreateView):
    model = Certificate
    form_class = CertificateForm
    title = "Add Certificate"
    media_parent_field = "certificate"


class CertificateUpdateView(PortfolioFormMixin, UpdateView):
    model = Certificate
    form_class = CertificateForm
    title = "Edit Certificate"
    media_parent_field = "certificate"


class CertificateDeleteView(PortfolioDeleteMixin):
    model = Certificate
    success_url = reverse_lazy("dashboard:certificate_list")
    title = "Delete Certificate"


class TrainingListView(PortfolioListView):
    model = Training
    title = "On the Job Training"
    create_url_name = "dashboard:training_create"
    update_url_name = "dashboard:training_update"
    delete_url_name = "dashboard:training_delete"
    columns = ("organization", "start_date", "end_date", "is_featured")


class TrainingCreateView(PortfolioFormMixin, CreateView):
    model = Training
    form_class = TrainingForm
    title = "Add Training"
    media_parent_field = "training"


class TrainingUpdateView(PortfolioFormMixin, UpdateView):
    model = Training
    form_class = TrainingForm
    title = "Edit Training"
    media_parent_field = "training"


class TrainingDeleteView(PortfolioDeleteMixin):
    model = Training
    success_url = reverse_lazy("dashboard:training_list")
    title = "Delete Training"


class ContactMessageListView(PortfolioListView):
    model = ContactMessage
    title = "Contact Messages"
    create_url_name = "dashboard:contactmessage_create"
    update_url_name = "dashboard:contactmessage_update"
    delete_url_name = "dashboard:contactmessage_delete"
    columns = ("email", "subject", "is_read", "created_at")


class ContactMessageCreateView(PortfolioFormMixin, CreateView):
    model = ContactMessage
    form_class = ContactMessageForm
    title = "Add Contact Message"


class ContactMessageUpdateView(PortfolioFormMixin, UpdateView):
    model = ContactMessage
    fields = "__all__"
    title = "Edit Contact Message"


class ContactMessageDeleteView(PortfolioDeleteMixin):
    model = ContactMessage
    success_url = reverse_lazy("dashboard:contactmessage_list")
    title = "Delete Contact Message"
