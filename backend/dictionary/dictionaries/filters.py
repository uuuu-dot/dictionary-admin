"""
字典管理过滤器
"""
import django_filters
from .models import Dictionary


class DictionaryFilter(django_filters.FilterSet):
    """
    字典过滤器
    支持按名称、编号、状态进行过滤
    """
    name = django_filters.CharFilter(
        field_name="name",
        lookup_expr="icontains",
        help_text="字典名称（模糊搜索）"
    )
    code = django_filters.CharFilter(
        field_name="code",
        lookup_expr="icontains",
        help_text="字典编号（模糊搜索）"
    )
    status = django_filters.BooleanFilter(
        field_name="status",
        help_text="状态（True=启用，False=禁用）"
    )
    
    class Meta:
        model = Dictionary
        fields = ["name", "code", "status"]

