from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path("admin/", admin.site.urls),

    path("accounts/", include("accounts.urls")),

    # (/login, /logout, /password_change)
    path("accounts/", include("django.contrib.auth.urls")),

    # главная страница
    path("", TemplateView.as_view(template_name="home.html"), name="home"),
]
