from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'tools_used', 'github_link')
    search_fields = ('title', 'one_sentence_summary', 'tools_used')
    prepopulated_fields = {'slug': ('title',)}
