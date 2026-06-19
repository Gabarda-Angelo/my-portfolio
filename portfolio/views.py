from collections import defaultdict

from django.contrib import messages
from django.db.models import Q
from django.urls import reverse, reverse_lazy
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
        context["search_query"] = self.request.GET.get("q", "") if hasattr(self, "request") else ""
        about_items = [
            {"title": item.title, "url": reverse("about") + f"#about-section-{item.pk}"}
            for item in AboutSection.objects.filter(is_published=True)[:12]
        ]
        extra_profiles = PersonalInfo.objects.filter(is_active=True)
        if context["profile"]:
            extra_profiles = extra_profiles.exclude(pk=context["profile"].pk)
        about_items.extend(
            {"title": item.headline, "url": reverse("about") + f"#extra-about-{item.pk}"}
            for item in extra_profiles[:12]
        )
        context["site_toc"] = [
            {
                "label": "Projects",
                "url": reverse("home") + "#projects",
                "items": [
                    {"title": item.title, "url": reverse("home") + f"#project-{item.pk}"}
                    for item in Project.objects.all()[:12]
                ],
            },
            {
                "label": "Blog",
                "url": reverse("blog"),
                "items": [
                    {"title": item.title, "url": reverse("blog_detail", args=[item.pk])}
                    for item in BlogPost.objects.filter(is_published=True)[:12]
                ],
            },
            {
                "label": "Resources",
                "url": reverse("resources"),
                "items": [
                    {"title": item.title, "url": reverse("resource_detail", args=[item.pk])}
                    for item in Resource.objects.all()[:12]
                ],
            },
            {
                "label": "Films",
                "url": reverse("films"),
                "items": [
                    {"title": item.title, "url": reverse("films") + f"#video-{item.pk}"}
                    for item in Video.objects.all()[:12]
                ],
            },
            {
                "label": "Certificates",
                "url": reverse("certificates"),
                "items": [
                    {"title": item.title, "url": reverse("certificates") + f"#certificate-{item.pk}"}
                    for item in Certificate.objects.all()[:12]
                ],
            },
            {
                "label": "About",
                "url": reverse("about"),
                "items": about_items,
            },
        ]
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
        extra_profiles = PersonalInfo.objects.filter(is_active=True)
        if context.get("profile"):
            extra_profiles = extra_profiles.exclude(pk=context["profile"].pk)
        context["extra_about_profiles"] = extra_profiles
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


class SearchView(PortfolioContextMixin, TemplateView):
    template_name = "portfolio/search_results.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get("q", "").strip()
        context["query"] = query
        results = []
        if query:
            for item in Project.objects.filter(
                Q(title__icontains=query) | Q(subtitle__icontains=query) | Q(summary__icontains=query) | Q(tech_stack__icontains=query)
            ):
                results.append({"type": "Project", "title": item.title, "url": reverse("home") + f"#project-{item.pk}", "summary": item.summary})
            for item in BlogPost.objects.filter(
                Q(title__icontains=query) | Q(subtitle__icontains=query) | Q(content__icontains=query),
                is_published=True,
            ):
                results.append({"type": "Blog", "title": item.title, "url": reverse("blog_detail", args=[item.pk]), "summary": item.subtitle or item.content})
            for item in Resource.objects.filter(Q(title__icontains=query) | Q(category__icontains=query) | Q(description__icontains=query)):
                results.append({"type": "Resource", "title": item.title, "url": reverse("resource_detail", args=[item.pk]), "summary": item.description})
            for item in Video.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)):
                results.append({"type": "Film", "title": item.title, "url": reverse("films") + f"#video-{item.pk}", "summary": item.description})
            for item in Certificate.objects.filter(Q(title__icontains=query) | Q(issuer__icontains=query) | Q(description__icontains=query)):
                results.append({"type": "Certificate", "title": item.title, "url": reverse("certificates") + f"#certificate-{item.pk}", "summary": item.description})
            for item in AboutSection.objects.filter(Q(title__icontains=query) | Q(body__icontains=query), is_published=True):
                results.append({"type": "About", "title": item.title, "url": reverse("about") + f"#about-section-{item.pk}", "summary": item.body})
        context["results"] = results
        return context
