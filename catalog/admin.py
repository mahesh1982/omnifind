from django.contrib import admin

from .models import MediaItem


@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display = ("title", "media_type", "status", "access_level", "uploaded_by", "created_at")
    list_filter = ("media_type", "status", "access_level", "category")
    search_fields = ("title", "description", "tags")
    readonly_fields = ("status", "uploaded_by", "created_at", "updated_at")

    def save_model(self, request, obj, form, change):
        if not change:
            obj.uploaded_by = request.user
        super().save_model(request, obj, form, change)