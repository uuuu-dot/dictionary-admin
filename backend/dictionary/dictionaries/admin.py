"""
字典管理后台配置
"""
from django.contrib import admin
from .models import Dictionary, DictionaryItem


@admin.register(Dictionary)
class DictionaryAdmin(admin.ModelAdmin):
    """
    字典管理后台
    """
    list_display = ["id", "name", "code", "status", "sort_order", "created_at"]
    list_filter = ["status", "created_at"]
    search_fields = ["name", "code"]
    ordering = ["sort_order", "id"]
    readonly_fields = ["created_at", "updated_at"]


@admin.register(DictionaryItem)
class DictionaryItemAdmin(admin.ModelAdmin):
    """
    字典项管理后台
    """
    list_display = ["id", "dictionary", "label", "value", "status", "sort_order"]
    list_filter = ["status", "dictionary", "created_at"]
    search_fields = ["label", "value"]
    ordering = ["sort_order", "id"]
    readonly_fields = ["created_at", "updated_at"]

