

from django.conf import settings
from django.db import models
from django.utils.functional import cached_property
from django.utils.text import slugify
from django.views.decorators import common
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

import random
import string
from datetime import timedelta, datetime


def get_random_string(length=5) -> str:
    # choose from all lowercase letter
    letters = string.ascii_lowercase
    result_str = ''.join(random.choice(letters) for i in range(length))
    return result_str


def add_int_to_date(value_date: datetime, value_int: int) -> datetime:
    """ Return a date from added int """
    return value_date + timedelta(days=value_int)


class DateUtil(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de mise a jours")

    class Meta:
        abstract = True
        
        
def rand_slug():
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(6))

class Description(models.Model):
    image = models.ImageField(null=True, verbose_name="Image")
    title = models.CharField(max_length=255, null=False, verbose_name="Titre")
    desc = models.TextField(verbose_name="Description")
    category = models.ForeignKey('MediaCategory', on_delete=models.SET_NULL, null=True)
    attachments = models.ForeignKey(to="MediaAttachment", on_delete=models.SET_NULL, null=True, blank=False,)
    class Meta:
        abstract = True


class SubscriptionType(DateUtil):
    type = models.CharField(max_length=255, null=True, verbose_name="type ")
    amount = models.DecimalField(decimal_places=4, max_digits=12, verbose_name="montant")

    class Meta:
        verbose_name = "Type d'abonnement "

    def __str__(self):
        return f'{self.type} '


class Subscription(DateUtil):
    """ Represent a subscription model. """
    DEFAULT_DURATION = 30

    user = models.ForeignKey(to=User, on_delete=models.PROTECT, null=False)
    start_date = models.DateTimeField(null=False, blank=False)
    sub_type = models.ForeignKey(to=SubscriptionType, null=True, on_delete=models.CASCADE)
    is_cancelled = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Abonnment"

    @property
    def end_date(self):
        """ Calculate the ending date. """
        return add_int_to_date(value_date=self.start_date, value_int=self.DEFAULT_DURATION)

class CancelledSubscription(DateUtil):
    user = user = models.ForeignKey(to=User, on_delete=models.PROTECT, null=False)
    target_sub = models.ForeignKey(to=Subscription,on_delete=models.CASCADE),
    reason = models.CharField(max_length=255,null=False,blank=False)
    is_approved = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = _("CancelledSubscription")
        verbose_name_plural = _("CancelledSubscriptions")

    def __str__(self):
        return f' {self.reason} '



class Serie(DateUtil, Description):

    def __str__(self):
        return f' {self.title}'

    class Meta:
        verbose_name = "Serie"
        verbose_name_plural = "Series"


class Episode(DateUtil):
    season = models.IntegerField(default=1)
    image = models.ImageField(null=True, verbose_name="Image")
    title = models.CharField(max_length=255, null=False, verbose_name="Titre")
    desc = models.TextField(verbose_name="Description")
    file = models.FileField(null=True)
    serie = models.ForeignKey(
        to=Serie,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f'{self.title}'


class Film(DateUtil, Description):
    file = models.FileField(null=True)

    def __str__(self):
        return f'{self.title}'


class MiscImage(DateUtil):
    image = models.ImageField()


class MediaAttachment(DateUtil):
    primary_image = models.ImageField(null=True)
    preview_video = models.FileField(null=True, blank=True)

    # other_images = models.ManyToManyField(to=MiscImage(),blank=True)

    class Meta:
        verbose_name = " Fichiers attachés"

    def __str__(self):
        if self.primary_image != None:
            return self.primary_image.name


class MediaCategory(DateUtil):
    name = models.CharField(max_length=255, null=True, verbose_name="Nom catégorie")

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = "Categorie"
        verbose_name_plural = "Categories"


class WatchList(DateUtil):
    """ User watchlist."""
    user = models.ForeignKey(to=settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)
    films = models.ForeignKey(to="FilmWatchList",
                              on_delete=models.CASCADE,
                              related_name="films_list",
                              null=True,
                              blank=True)
    series = models.ForeignKey(to="SerieWatchList",
                               on_delete=models.CASCADE,
                               related_name="serie_list",
                               null=True,
                               blank=True
                               )
    pass


class FilmWatchList(DateUtil):
    """ Film watch list."""
    user = models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    items = models.ForeignKey(to=Film, on_delete=models.CASCADE)


class SerieWatchList(DateUtil):
    """ Series watch list."""
    user = models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    items = models.ForeignKey(to=Serie, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Watchlist"
        verbose_name_plural = "Watchlists"


class BackgroundVideo(DateUtil):
    """  Allow adding background video to template. """
    video = models.FileField(upload_to="background_video/")

class NotificationTopic(DateUtil):
    """
    Represent notification topics.
    """
    name=models.CharField(max_length=50,null=True)
    description = models.TextField(null=True,blank=True)

class Notification(DateUtil):
    """ Notifications"""
    NOTIF_LEVEL=(
        (0,"INFORMATION"),
        (1,"ALERT"),
        (2,"URGENCY")
    )
    is_broadcasting = models.BooleanField(default=False)
    user = models.ForeignKey(to=settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE,
                             null=True,
                             blank=True)
    level = models.IntegerField(choices=NOTIF_LEVEL,default=0)
    topic = models.OneToOneField(NotificationTopic,on_delete=models.CASCADE,
                                 null=True)
    object = models.TextField(max_length=225,null=True,blank=True)
    message = models.TextField()
