from django.contrib import admin

from .models import (
    Serie,
    Film,
    Episode,
    MediaCategory,
    SubscriptionType, Subscription,
    MediaAttachment, BackgroundVideo, SerieWatchList, WatchList, FilmWatchList
)

admin.site.site_header = 'STREAMA'
admin.site.site_title = 'Administration streaming'


# admin.site.index_title = 'Coffeehouse administration'
# admin.empty_value_display = '**Empty**'

# admin.site.register(Serie)

# admin.site.register(Episode)

admin.site.register(MediaAttachment)
admin.site.register(BackgroundVideo)
admin.site.register(FilmWatchList)
admin.site.register(SerieWatchList)
admin.site.register(WatchList)


class EpisodeAdmin(admin.TabularInline):
    model = Episode


@admin.register(Serie)
class SerieAdmin(admin.ModelAdmin):
    list_display = ( "title", "category")
    inlines = [
        EpisodeAdmin,
    ]


@admin.register(MediaCategory)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at", "show_average_film")

    def show_average_film(self, obj):
        from django.db.models import Count
        _result = Film.objects.filter(category=obj).aggregate(Count("id"))
        return _result["id__count"]

    show_average_film.short_description = "Total Films"


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ('title', 'desc', 'category','attachments')


@admin.register(SubscriptionType)
class SubscritptionTypeInlineAdmin(admin.ModelAdmin):
    fields = ("type", "amount")


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user", "sub_type","end_date")

