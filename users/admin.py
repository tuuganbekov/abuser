from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User
from .forms import UserCreationForm, UserChangeForm


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = UserCreationForm
    form = UserChangeForm

    model = User

    list_display = ("phone",  "is_staff", "is_superuser", )
    ordering = ("phone", )

    fieldsets = (
        ("Main", {"fields": ("phone", "password")}),
        ("Permissions", {"fields": (
            "is_active", 
            "is_staff", 
            "is_superuser", 
            "groups", 
            "user_permissions"
        )})
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "phone",
                    "password1",
                    "password2",
                ),
            },
        ),
    )

    search_fields = ("phone", )
