from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SchoolViewset

router = DefaultRouter()
router.register(r'school',SchoolViewset)

urlpatterns = [
    path('', include(router.urls)),
]