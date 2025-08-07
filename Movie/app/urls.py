from django.urls import include, path
from rest_framework import routers
#from . import views
from .views import BlogViewSet
router=routers.DefaultRouter()
router.register(r'blogs',BlogViewSet)


urlpatterns = [
    path('',include(router.urls)),
]
