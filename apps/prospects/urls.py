from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

router.register(r"", views.ProspectViewSet)

urlpatterns = [] + router.urls