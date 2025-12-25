"""
字典管理测试用例
"""
from django.test import TestCase
from .models import Dictionary, DictionaryItem


class DictionaryModelTest(TestCase):
    """
    字典模型测试
    """
    def setUp(self):
        self.dictionary = Dictionary.objects.create(
            name="测试字典",
            code="test_dict",
            status=True,
            sort_order=1
        )
    
    def test_dictionary_creation(self):
        """测试字典创建"""
        self.assertEqual(self.dictionary.name, "测试字典")
        self.assertEqual(self.dictionary.code, "test_dict")
        self.assertTrue(self.dictionary.status)
    
    def test_dictionary_str(self):
        """测试字典字符串表示"""
        self.assertEqual(str(self.dictionary), "测试字典 (test_dict)")


class DictionaryItemModelTest(TestCase):
    """
    字典项模型测试
    """
    def setUp(self):
        self.dictionary = Dictionary.objects.create(
            name="测试字典",
            code="test_dict"
        )
        self.item = DictionaryItem.objects.create(
            dictionary=self.dictionary,
            label="测试项",
            value="test_value",
            status=True
        )
    
    def test_dictionary_item_creation(self):
        """测试字典项创建"""
        self.assertEqual(self.item.label, "测试项")
        self.assertEqual(self.item.value, "test_value")
        self.assertEqual(self.item.dictionary, self.dictionary)

