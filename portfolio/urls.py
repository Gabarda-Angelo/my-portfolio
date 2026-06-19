from django.urls import path

from . import views


urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("blog/", views.BlogListView.as_view(), name="blog"),
    path("blog/<int:pk>/", views.BlogDetailView.as_view(), name="blog_detail"),
    path("resources/", views.ResourceListView.as_view(), name="resources"),
    path("resources/<int:pk>/", views.ResourceDetailView.as_view(), name="resource_detail"),
    path("films/", views.VideoListView.as_view(), name="films"),
    path("cv/", views.CVView.as_view(), name="cv"),
    path("about/", views.AboutView.as_view(), name="about"),
    path("certificates/", views.CertificateListView.as_view(), name="certificates"),
    path("training/", views.TrainingListView.as_view(), name="training"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("search/", views.SearchView.as_view(), name="search"),
]
