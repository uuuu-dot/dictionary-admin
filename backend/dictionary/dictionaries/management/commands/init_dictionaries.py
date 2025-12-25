"""
初始化字典数据命令
用于创建一些常用的字典数据
"""
from django.core.management.base import BaseCommand
from dictionaries.models import Dictionary, DictionaryItem


class Command(BaseCommand):
    help = '初始化字典数据'

    def handle(self, *args, **options):
        self.stdout.write('开始初始化字典数据...')

        # 创建启用/禁用-布尔值字典
        dict1, created = Dictionary.objects.get_or_create(
            code='button_status_bool',
            defaults={
                'name': '启用/禁用-布尔值',
                'status': True,
                'sort_order': 1,
            }
        )
        if created:
            DictionaryItem.objects.get_or_create(
                dictionary=dict1,
                value='true',
                defaults={'label': '启用', 'status': True, 'sort_order': 1}
            )
            DictionaryItem.objects.get_or_create(
                dictionary=dict1,
                value='false',
                defaults={'label': '禁用', 'status': True, 'sort_order': 2}
            )
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict1.name}'))

        # 创建系统按钮字典
        dict2, created = Dictionary.objects.get_or_create(
            code='system_button',
            defaults={
                'name': '系统按钮',
                'status': True,
                'sort_order': 2,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict2.name}'))

        # 创建启用/禁用-数字值字典
        dict3, created = Dictionary.objects.get_or_create(
            code='button_status_number',
            defaults={
                'name': '启用/禁用-数字值',
                'status': True,
                'sort_order': 3,
            }
        )
        if created:
            DictionaryItem.objects.get_or_create(
                dictionary=dict3,
                value='1',
                defaults={'label': '启用', 'status': True, 'sort_order': 1}
            )
            DictionaryItem.objects.get_or_create(
                dictionary=dict3,
                value='0',
                defaults={'label': '禁用', 'status': True, 'sort_order': 2}
            )
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict3.name}'))

        # 创建是/否-布尔值字典
        dict4, created = Dictionary.objects.get_or_create(
            code='button_whether_bool',
            defaults={
                'name': '是/否-布尔值',
                'status': True,
                'sort_order': 4,
            }
        )
        if created:
            DictionaryItem.objects.get_or_create(
                dictionary=dict4,
                value='true',
                defaults={'label': '是', 'status': True, 'sort_order': 1}
            )
            DictionaryItem.objects.get_or_create(
                dictionary=dict4,
                value='false',
                defaults={'label': '否', 'status': True, 'sort_order': 2}
            )
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict4.name}'))

        # 创建是/否-数字值字典
        dict5, created = Dictionary.objects.get_or_create(
            code='button_whether_number',
            defaults={
                'name': '是/否-数字值',
                'status': True,
                'sort_order': 5,
            }
        )
        if created:
            DictionaryItem.objects.get_or_create(
                dictionary=dict5,
                value='1',
                defaults={'label': '是', 'status': True, 'sort_order': 1}
            )
            DictionaryItem.objects.get_or_create(
                dictionary=dict5,
                value='0',
                defaults={'label': '否', 'status': True, 'sort_order': 2}
            )
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict5.name}'))

        # 创建用户类型字典
        dict6, created = Dictionary.objects.get_or_create(
            code='user_type',
            defaults={
                'name': '用户类型',
                'status': True,
                'sort_order': 6,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict6.name}'))

        # 创建表单类型字典
        dict7, created = Dictionary.objects.get_or_create(
            code='config_form_type',
            defaults={
                'name': '表单类型',
                'status': True,
                'sort_order': 7,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict7.name}'))

        # 创建性别字典
        dict8, created = Dictionary.objects.get_or_create(
            code='gender',
            defaults={
                'name': '性别',
                'status': True,
                'sort_order': 8,
            }
        )
        if created:
            DictionaryItem.objects.get_or_create(
                dictionary=dict8,
                value='male',
                defaults={'label': '男', 'status': True, 'sort_order': 1}
            )
            DictionaryItem.objects.get_or_create(
                dictionary=dict8,
                value='female',
                defaults={'label': '女', 'status': True, 'sort_order': 2}
            )
            self.stdout.write(self.style.SUCCESS(f'创建字典: {dict8.name}'))

        self.stdout.write(self.style.SUCCESS('字典数据初始化完成！'))

