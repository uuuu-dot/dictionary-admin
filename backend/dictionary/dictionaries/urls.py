"""
字典管理路由配置
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DictionaryViewSet, DictionaryItemViewSet

router = DefaultRouter()
router.register(r"dictionaries", DictionaryViewSet, basename="dictionary")
router.register(r"dictionary-items", DictionaryItemViewSet, basename="dictionary-item")

urlpatterns = [
    path("", include(router.urls)),
]

