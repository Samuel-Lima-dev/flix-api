from django.contrib import admin
from .models import Actor, Nationality

@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ('name', 'nationality')

@admin.register(Nationality)
class NationalityAdmin(admin.ModelAdmin):
    list_display = ('name',)