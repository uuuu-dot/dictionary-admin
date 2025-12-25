"""
字典管理序列化器
"""
from rest_framework import serializers
from .models import Dictionary, DictionaryItem


class DictionaryItemSerializer(serializers.ModelSerializer):
    """
    字典项序列化器
    """
    class Meta:
        model = DictionaryItem
        fields = [
            "id",
            "label",
            "value",
            "status",
            "sort_order",
            "extra_data",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class DictionarySerializer(serializers.ModelSerializer):
    """
    字典序列化器
    """
    items_count = serializers.IntegerField(
        source="items.count",
        read_only=True,
        help_text="字典项数量"
    )
    
    class Meta:
        model = Dictionary
        fields = [
            "id",
            "name",
            "code",
            "status",
            "sort_order",
            "description",
            "items_count",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]
    
    def validate_code(self, value):
        """
        验证字典编号格式
        """
        import re
        if not re.match(r'^[a-z][a-z0-9_]*$', value):
            raise serializers.ValidationError(
                "字典编号只能包含小写字母、数字和下划线，且必须以字母开头"
            )
        return value


class DictionaryDetailSerializer(serializers.ModelSerializer):
    """
    字典详情序列化器（包含字典项列表）
    """
    items = DictionaryItemSerializer(many=True, read_only=True)
    items_count = serializers.IntegerField(
        source="items.count",
        read_only=True
    )
    
    class Meta:
        model = Dictionary
        fields = [
            "id",
            "name",
            "code",
            "status",
            "sort_order",
            "description",
            "items",
            "items_count",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class DictionaryItemCreateSerializer(serializers.ModelSerializer):
    """
    字典项创建序列化器
    """
    class Meta:
        model = DictionaryItem
        fields = [
            "id",
            "dictionary",
            "label",
            "value",
            "status",
            "sort_order",
            "extra_data",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]
    
    def validate(self, attrs):
        """
        验证同一字典下值必须唯一
        """
        dictionary = attrs.get("dictionary")
        value = attrs.get("value")
        
        if dictionary and value:
            # 如果是更新操作，排除当前实例
            if self.instance:
                existing = DictionaryItem.objects.filter(
                    dictionary=dictionary,
                    value=value
                ).exclude(pk=self.instance.pk)
            else:
                existing = DictionaryItem.objects.filter(
                    dictionary=dictionary,
                    value=value
                )
            
            if existing.exists():
                raise serializers.ValidationError({
                    "value": "该字典下已存在相同的值"
                })
        
        return attrs

