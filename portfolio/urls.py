from django.urls import path

from . import views
from django.conf import settings
from django.conf.urls.static import static






urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("projects/<int:pk>/", views.ProjectDetailView.as_view(), name="project_detail"),
    path("resources/", views.ResourceListView.as_view(), name="resources"),
    path("resources/<int:pk>/", views.ResourceDetailView.as_view(), name="resource_detail"),
    path("films/", views.VideoListView.as_view(), name="films"),
    path("cv/", views.CVView.as_view(), name="cv"),
    path("about/", views.AboutView.as_view(), name="about"),
    path("about/<int:pk>/", views.AboutSectionDetailView.as_view(), name="about_detail"),
    path("certificates/", views.CertificateListView.as_view(), name="certificates"),
    path("achievements/<int:pk>/", views.AchievementDetailView.as_view(), name="achievement_detail"),
    path("training/", views.TrainingListView.as_view(), name="training"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("search/", views.SearchView.as_view(), name="search"),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
