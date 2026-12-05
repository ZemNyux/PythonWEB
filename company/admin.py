from django.contrib import admin
from django.utils.html import format_html

from .models import Client, Contract, Department, Employee, Project


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'head_name', 'is_active')
    list_display_links = ('name',)
    list_filter = ('is_active',)
    search_fields = ('name', 'code', 'head_name')
    prepopulated_fields = {'code': ('name',)}
    list_per_page = 25


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position', 'email', 'department')
    list_display_links = ('full_name',)
    list_filter = ('department',)
    search_fields = ('full_name', 'email', 'position')
    list_per_page = 25
    autocomplete_fields = ('department',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('project_image', 'code', 'title', 'status', 'budget', 'start_date')
    list_display_links = ('title',)
    list_filter = ('status',)
    search_fields = ('title', 'code')
    date_hierarchy = 'start_date'
    ordering = ('-start_date', 'title')
    list_per_page = 25
    fields = ('title', 'code', 'status', 'budget', 'start_date', 'image', 'image_preview')
    readonly_fields = ('image_preview',)

    @admin.display(description='Фото')
    def project_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:56px;height:40px;object-fit:cover;border-radius:4px;" />',
                obj.image.url,
            )
        return '—'

    @admin.display(description='Поточне зображення')
    def image_preview(self, obj):
        if obj and obj.image:
            return format_html('<img src="{}" style="max-width:320px;max-height:220px;object-fit:contain;" />', obj.image.url)
        return 'Зображення ще не додано.'


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'industry', 'country', 'is_active')
    list_display_links = ('name',)
    list_filter = ('is_active', 'country')
    search_fields = ('name', 'contact_email')
    list_per_page = 25


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('number', 'title', 'client', 'amount', 'signed_on')
    list_display_links = ('number',)
    list_filter = ('signed_on',)
    search_fields = ('number', 'title', 'client__name')
    list_per_page = 25
    autocomplete_fields = ('client',)
