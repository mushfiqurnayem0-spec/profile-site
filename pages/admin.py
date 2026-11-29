
from django.contrib import admin

from .models import (
    Project,
    Category,
    Technology,
    ContactMessage,
    ProjectImage
)


# Project Gallery Inline
class ProjectImageInline(admin.TabularInline):

    model = ProjectImage
    extra = 1


# Project Admin
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'category',
        'year',
    )

    search_fields = (
        'name',
        'description',
    )

    list_filter = (
        'category',
        'year',
        'technologies',
    )

    filter_horizontal = ('technologies',)

    inlines = [ProjectImageInline]


# Category Admin
admin.site.register(Category)


# Technology Admin
admin.site.register(Technology)


# Contact Message Admin
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'subject',
        'created_at'
    )

    search_fields = (
        'name',
        'email',
        'subject'
    )

    ordering = ('-created_at',)

    readonly_fields = ('created_at',)

    fields = (
        'name',
        'email',
        'subject',
        'message',
        'created_at'
    )

    list_filter = ('created_at',)

    date_hierarchy = 'created_at'

    list_per_page = 3
