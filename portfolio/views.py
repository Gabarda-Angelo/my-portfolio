from collections import defaultdict
from math import ceil

from django.contrib import messages
from django.db.models import Count, Q
from django.urls import reverse, reverse_lazy
from django.views.generic import DetailView, FormView, ListView
from django.views.generic import TemplateView

from .forms import ContactMessageForm
from .models import (
    Achievement,
    AboutSection,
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
        context["introduction"] = PersonalInfo.objects.filter(is_active=True).exclude(introduction="").values_list("introduction", flat=True).first()
        context["search_query"] = self.request.GET.get("q", "") if hasattr(self, "request") else ""
        about_items = [
            {"title": item.title, "url": reverse("about_detail", args=[item.pk])}
            for item in AboutSection.objects.filter(is_published=True)[:12]
        ]
        extra_profiles = PersonalInfo.objects.filter(is_active=True)
        if context["profile"]:
            extra_profiles = extra_profiles.exclude(pk=context["profile"].pk)
        about_items.extend(
            {"title": item.headline, "url": reverse("about") + f"#extra-about-{item.pk}"}
            for item in extra_profiles[:12]
        )
        ordered_videos = list(Video.objects.order_by("playlist", "order", "-published_on", "title"))
        video_count = len(ordered_videos)
        film_pages = []
        for page_number in range(1, ceil(video_count / 8) + 1):
            page_videos = ordered_videos[(page_number - 1) * 8 : page_number * 8]
            videos_by_playlist = defaultdict(list)
            for video in page_videos:
                videos_by_playlist[video.playlist or "More videos"].append(video)
            film_pages.append(
                {
                    "title": f"Page {page_number} · {len(page_videos)} videos",
                    "url": reverse("films") + f"?page={page_number}#films-top",
                    "children": [
                        {
                            "title": playlist,
                            "children": [
                                {
                                    "title": video.title,
                                    "url": reverse("films") + f"?page={page_number}#video-{video.pk}",
                                }
                                for video in playlist_videos
                            ],
                        }
                        for playlist, playlist_videos in videos_by_playlist.items()
                    ],
                }
            )
        context["site_toc"] = [
            {
                "label": "Projects",
                "url": reverse("home") + "#projects",
                "items": [
                    {"title": item.title, "url": reverse("project_detail", args=[item.pk])}
                    # Keep every project reachable from Find & Navigate.
                    for item in Project.objects.all()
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
                "items": film_pages,
            },
            {
                "label": "Certificates & Awards",
                "url": reverse("certificates"),
                "items": [
                    {"title": item.title, "url": reverse("certificates") + f"#certificate-{item.pk}"}
                    for item in Achievement.objects.filter(achievement_type="certification")
                ] + [
                    {"title": item.title, "url": reverse("certificates") + f"#award-{item.pk}"}
                    for item in Achievement.objects.filter(achievement_type="award")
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
        context["certificates"] = Achievement.objects.filter(achievement_type="certification", is_featured=True)
        context["experience"] = Experience.objects.all()
        context["training"] = Training.objects.all()
        context["education"] = Education.objects.all()
        context["references"] = Reference.objects.filter(is_public=True)
        context["resources"] = Resource.objects.filter(is_featured=True)[:4]
        context["videos"] = Video.objects.filter(is_featured=True)[:2]
        return context


class ProjectDetailView(PortfolioContextMixin, DetailView):
    model = Project
    template_name = "portfolio/project_detail.html"
    context_object_name = "project"


class ResourceListView(PortfolioContextMixin, ListView):
    model = Resource
    template_name = "portfolio/resource_list.html"
    context_object_name = "resources"

    def get_queryset(self):
        return Resource.objects.order_by("-is_featured", "featured_order", "order", "resource_type", "category", "title")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        grouped = defaultdict(list)
        resources = context["resources"]
        context["featured_resources"] = [resource for resource in resources if resource.is_featured]
        for resource in resources:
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
    paginate_by = 15

    def get_queryset(self):
        # Keep named playlists first and the ungrouped "More videos" section last.
        return Video.objects.order_by("playlist", "order", "-published_on", "title")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["playlist_video_counts"] = {
            row["playlist"]: row["total"]
            for row in Video.objects.values("playlist").annotate(total=Count("pk"))
        }
        return context


class CVView(PortfolioContextMixin, TemplateView):
    template_name = "portfolio/cv.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["experience"] = Experience.objects.all()
        context["education"] = Education.objects.all()
        context["training"] = Training.objects.all()
        context["projects"] = Project.objects.all()
        context["skills"] = Skill.objects.all()
        context["certificates"] = Achievement.objects.filter(achievement_type="certification")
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


class AboutSectionDetailView(PortfolioContextMixin, DetailView):
    model = AboutSection
    template_name = "portfolio/about_detail.html"
    context_object_name = "section"

    def get_queryset(self):
        return AboutSection.objects.filter(is_published=True)


class CertificateListView(PortfolioContextMixin, ListView):
    model = Achievement
    template_name = "portfolio/certificate_list.html"
    context_object_name = "certificates"

    def get_queryset(self):
        return Achievement.objects.filter(achievement_type="certification")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["notable_records"] = Achievement.objects.filter(is_featured=True)
        context["awards"] = Achievement.objects.filter(achievement_type="award")
        return context


class AchievementDetailView(PortfolioContextMixin, DetailView):
    model = Achievement
    template_name = "portfolio/achievement_detail.html"
    context_object_name = "achievement"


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
                results.append({"type": "Project", "title": item.title, "url": reverse("project_detail", args=[item.pk]), "summary": item.summary})
            for item in Resource.objects.filter(Q(title__icontains=query) | Q(category__icontains=query) | Q(description__icontains=query)):
                results.append({"type": "Resource", "title": item.title, "url": reverse("resource_detail", args=[item.pk]), "summary": item.description})
            for item in Video.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)):
                results.append({"type": "Film", "title": item.title, "url": reverse("films") + f"#video-{item.pk}", "summary": item.description})
            for item in Achievement.objects.filter(
                Q(title__icontains=query) | Q(organization__icontains=query) | Q(description__icontains=query),
                achievement_type="certification",
            ):
                results.append({"type": "Certificate", "title": item.title, "url": reverse("certificates") + f"#certificate-{item.pk}", "summary": item.description})
            for item in AboutSection.objects.filter(Q(title__icontains=query) | Q(body__icontains=query), is_published=True):
                results.append({"type": "About", "title": item.title, "url": reverse("about_detail", args=[item.pk]), "summary": item.body})
        context["results"] = results
        return context
