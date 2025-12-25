"""
字典管理数据模型
"""
from django.db import models
from django.utils import timezone
from django.core.validators import RegexValidator


class Dictionary(models.Model):
    """
    字典主表模型
    用于存储字典的基本信息
    """
    # 字典名称
    name = models.CharField(
        max_length=100,
        verbose_name="字典名称",
        help_text="字典的显示名称"
    )
    
    # 字典编号（唯一标识）
    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="字典编号",
        help_text="字典的唯一标识符，用于程序调用",
        validators=[
            RegexValidator(
                regex=r'^[a-z][a-z0-9_]*$',
                message="字典编号只能包含小写字母、数字和下划线，且必须以字母开头"
            )
        ]
    )
    
    # 状态：启用/禁用
    status = models.BooleanField(
        default=True,
        verbose_name="状态",
        help_text="True表示启用，False表示禁用"
    )
    
    # 排序字段
    sort_order = models.IntegerField(
        default=0,
        verbose_name="排序",
        help_text="用于控制字典的显示顺序，数字越小越靠前"
    )
    
    # 描述信息
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="描述",
        help_text="字典的详细描述信息"
    )
    
    # 创建时间
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="创建时间"
    )
    
    # 更新时间
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="更新时间"
    )
    
    class Meta:
        db_table = "dictionary"
        verbose_name = "字典"
        verbose_name_plural = "字典管理"
        ordering = ["sort_order", "id"]
        indexes = [
            models.Index(fields=["code"]),
            models.Index(fields=["status"]),
            models.Index(fields=["sort_order"]),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class DictionaryItem(models.Model):
    """
    字典项模型
    用于存储字典的具体配置项
    """
    # 关联的字典
    dictionary = models.ForeignKey(
        Dictionary,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="所属字典",
        help_text="该字典项所属的字典"
    )
    
    # 字典项标签（显示名称）
    label = models.CharField(
        max_length=100,
        verbose_name="标签",
        help_text="字典项的显示名称"
    )
    
    # 字典项值
    value = models.CharField(
        max_length=100,
        verbose_name="值",
        help_text="字典项的实际值，用于程序使用"
    )
    
    # 状态：启用/禁用
    status = models.BooleanField(
        default=True,
        verbose_name="状态",
        help_text="True表示启用，False表示禁用"
    )
    
    # 排序字段
    sort_order = models.IntegerField(
        default=0,
        verbose_name="排序",
        help_text="用于控制字典项的显示顺序"
    )
    
    # 扩展字段（JSON格式，用于存储额外信息）
    extra_data = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="扩展数据",
        help_text="用于存储字典项的额外信息，JSON格式"
    )
    
    # 创建时间
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="创建时间"
    )
    
    # 更新时间
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="更新时间"
    )
    
    class Meta:
        db_table = "dictionary_item"
        verbose_name = "字典项"
        verbose_name_plural = "字典项管理"
        ordering = ["sort_order", "id"]
        unique_together = [["dictionary", "value"]]  # 同一字典下值必须唯一
        indexes = [
            models.Index(fields=["dictionary", "status"]),
            models.Index(fields=["dictionary", "sort_order"]),
        ]
    
    def __str__(self):
        return f"{self.label} ({self.value})"

