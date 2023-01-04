from django.contrib import admin

from .models import (
    Serie,
    Film,
    Episode,
    Abonnement,
)

#admin.site.register(Serie)
admin.site.register(Film)
#admin.site.register(Episode)
admin.site.register(Abonnement)

class EpisodeAdmin(admin.TabularInline):
    model = Episode

@admin.register(Serie)
class SerieAdmin(admin.ModelAdmin):
    inlines = [
        EpisodeAdmin,
    ]