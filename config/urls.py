from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Swagger
    path("", include("config.swagger_config")),
    # Auth
    path("authentication/", include("apps.authentication.urls")),
    # Admin
    path("admin/", admin.site.urls),
    # Apps
    path("users/", include("apps.users.urls")),
    path("catalogs/", include("apps.catalogs.urls")),
    path("binnacles/", include("apps.binnacles.urls")),
    path("departments/", include("apps.departments.urls")),
    path("job-positions/", include("apps.job_positions.urls")),
    path("vacancies/", include("apps.vacancies.urls")),
    path("prospects/", include("apps.prospects.urls")),
    path("appointments/", include("apps.appointments.urls")),
]
