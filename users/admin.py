from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import CustomUser


class CustomUserAdmin(UserAdmin):
    ordering = ("pk",)
    list_display = (
        "email",
        "first_name",
        "last_name",
        "date_joined",
        "is_staff",
        "is_active",
    )

    list_filter = (
        "email",
        "is_staff",
        "is_active",
    )


admin.site.register(CustomUser, CustomUserAdmin)
