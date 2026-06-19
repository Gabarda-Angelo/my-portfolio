from collections import defaultdict

from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import DetailView, FormView, ListView
from django.views.generic import TemplateView

from .forms import ContactMessageForm
from .models import (
    Achievement,
    AboutSection,
    BlogPost,
    Certificate,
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


class PortfolioContextMixin:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["profile"] = PersonalInfo.objects.filter(is_active=True).first()
        return context


class HomeView(PortfolioContextMixin, TemplateView):
    template_name = "portfolio/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        skills_by_category = defaultdict(list)
        for skill in Skill.objects.all():
            skills_by_category[skill.get_category_display()].append(skill)
        context["skills_by_category"] = dict(skills_by_category)
        context["featured_projects"] = Project.objects.filter(is_featured=True)
        context["projects"] = Project.objects.all()
        context["achievements"] = Achievement.objects.all()
        context["certificates"] = Certificate.objects.filter(is_featured=True)
        context["experience"] = Experience.objects.all()
        context["training"] = Training.objects.all()
        context["education"] = Education.objects.all()
        context["references"] = Reference.objects.filter(is_public=True)
        context["resources"] = Resource.objects.filter(is_featured=True)[:4]
        context["videos"] = Video.objects.filter(is_featured=True)[:2]
        return context


class BlogListView(PortfolioContextMixin, ListView):
    model = BlogPost
    template_name = "portfolio/blog_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class BlogDetailView(PortfolioContextMixin, DetailView):
    model = BlogPost
    template_name = "portfolio/blog_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class ResourceListView(PortfolioContextMixin, ListView):
    model = Resource
    template_name = "portfolio/resource_list.html"
    context_object_name = "resources"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        grouped = defaultdict(list)
        for resource in context["resources"]:
            grouped[resource.get_resource_type_display()].append(resource)
        context["grouped_resources"] = dict(grouped)
        return context


class ResourceDetailView(PortfolioContextMixin, DetailView):
    model = Resource
    template_name = "portfolio/resource_detail.html"
    context_object_name = "resource"


class VideoListView(PortfolioContextMixin, ListView):
    model = Video
    template_name = "portfolio/video_list.html"
    context_object_name = "videos"


class CVView(PortfolioContextMixin, TemplateView):
    template_name = "portfolio/cv.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["experience"] = Experience.objects.all()
        context["education"] = Education.objects.all()
        context["training"] = Training.objects.all()
        context["projects"] = Project.objects.all()
        context["skills"] = Skill.objects.all()
        context["certificates"] = Certificate.objects.all()
        return context


class AboutView(PortfolioContextMixin, TemplateView):
    template_name = "portfolio/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["about_sections"] = AboutSection.objects.filter(is_published=True)
        return context


class CertificateListView(PortfolioContextMixin, ListView):
    model = Certificate
    template_name = "portfolio/certificate_list.html"
    context_object_name = "certificates"


class TrainingListView(PortfolioContextMixin, ListView):
    model = Training
    template_name = "portfolio/training_list.html"
    context_object_name = "training"


class ContactView(PortfolioContextMixin, FormView):
    template_name = "portfolio/contact.html"
    form_class = ContactMessageForm
    success_url = reverse_lazy("contact")

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Thanks. Your message has been saved.")
        return super().form_valid(form)
