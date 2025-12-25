"""
字典管理视图集
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Q
from django.conf import settings

from .models import Dictionary, DictionaryItem
from .serializers import (
    DictionarySerializer,
    DictionaryDetailSerializer,
    DictionaryItemSerializer,
    DictionaryItemCreateSerializer,
)
from .filters import DictionaryFilter


class DictionaryViewSet(viewsets.ModelViewSet):
    """
    字典管理视图集
    
    提供字典的CRUD操作：
    - list: 获取字典列表（支持搜索、过滤、分页）
    - retrieve: 获取字典详情（包含字典项列表）
    - create: 创建新字典
    - update: 更新字典信息
    - partial_update: 部分更新字典信息
    - destroy: 删除字典
    - toggle_status: 切换字典状态
    """
    queryset = Dictionary.objects.all()
    serializer_class = DictionarySerializer
    # 开发环境允许匿名访问，生产环境建议使用 IsAuthenticated
    permission_classes = [AllowAny] if settings.DEBUG else []
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = DictionaryFilter
    search_fields = ["name", "code", "description"]
    ordering_fields = ["sort_order", "created_at", "updated_at"]
    ordering = ["sort_order", "id"]
    
    def get_serializer_class(self):
        """
        根据不同的操作返回不同的序列化器
        """
        if self.action == "retrieve":
            return DictionaryDetailSerializer
        return DictionarySerializer
    
    @action(detail=True, methods=["post"])
    def toggle_status(self, request, pk=None):
        """
        切换字典状态
        """
        dictionary = self.get_object()
        dictionary.status = not dictionary.status
        dictionary.save()
        
        serializer = self.get_serializer(dictionary)
        return Response(serializer.data)
    
    def destroy(self, request, *args, **kwargs):
        """
        删除字典（同时删除关联的字典项）
        """
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"message": "字典删除成功"},
            status=status.HTTP_204_NO_CONTENT
        )


class DictionaryItemViewSet(viewsets.ModelViewSet):
    """
    字典项管理视图集
    
    提供字典项的CRUD操作：
    - list: 获取字典项列表（支持过滤、分页）
    - retrieve: 获取字典项详情
    - create: 创建新字典项
    - update: 更新字典项信息
    - partial_update: 部分更新字典项信息
    - destroy: 删除字典项
    - toggle_status: 切换字典项状态
    """
    queryset = DictionaryItem.objects.select_related("dictionary").all()
    serializer_class = DictionaryItemSerializer
    # 开发环境允许匿名访问，生产环境建议使用 IsAuthenticated
    permission_classes = [AllowAny] if settings.DEBUG else []
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["label", "value"]
    ordering_fields = ["sort_order", "created_at"]
    ordering = ["sort_order", "id"]
    
    def get_serializer_class(self):
        """
        根据不同的操作返回不同的序列化器
        """
        if self.action in ["create", "update", "partial_update"]:
            return DictionaryItemCreateSerializer
        return DictionaryItemSerializer
    
    def get_queryset(self):
        """
        根据字典ID过滤字典项
        """
        queryset = super().get_queryset()
        dictionary_id = self.request.query_params.get("dictionary_id", None)
        if dictionary_id:
            queryset = queryset.filter(dictionary_id=dictionary_id)
        return queryset
    
    @action(detail=True, methods=["post"])
    def toggle_status(self, request, pk=None):
        """
        切换字典项状态
        """
        item = self.get_object()
        item.status = not item.status
        item.save()
        
        serializer = self.get_serializer(item)
        return Response(serializer.data)

