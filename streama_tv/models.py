from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User

import random
import string


def get_random_string(length=5) -> str:
    # choose from all lowercase letter
    letters = string.ascii_lowercase
    result_str = ''.join(random.choice(letters) for i in range(length))
    return result_str


class DateUtil(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de mise a jours")

    class Meta:
        abstract = True


class Description(models.Model):
    image = models.ImageField(null=True, verbose_name="Image")
    title = models.CharField(max_length=255, null=False, verbose_name="Titre")
    desc = models.TextField(verbose_name="Description")
    category = models.ForeignKey('MediaCategory', on_delete=models.SET_NULL, null=True)

    class Meta:
        abstract = True


class SubscriptionType(DateUtil):
    type = models.CharField(max_length=255, null=True)
    amount = models.DecimalField(decimal_places=4, max_digits=12)


class Subscription(DateUtil):
    """ Represent a subscription model. """
    user = models.ForeignKey(to=User,on_delete=models.PROTECT,null=False)
    start_date = models.DateTimeField(null=False, blank=False)
    end_date = models.DateTimeField(null=True, blank=False)
    cancelled_date = models.DateTimeField(null=True, blank=True)
    sub_type = models.ForeignKey(to=SubscriptionType, null=True, on_delete=models.CASCADE)
    is_cancelled = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Abonnment"


class Serie(DateUtil, Description):
    name = models.CharField(max_length=255, null=True, verbose_name="Nom")

    def __str__(self):
        return f'{self.name} {self.title}'

    class Meta:
        verbose_name = "Serie"
        verbose_name_plural = "Series"


class Episode(DateUtil):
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
    preview_video = models.FileField(null=True)
    other_images = models.ManyToManyField(to=MiscImage())

    class Meta:
        verbose_name = " Fichiers attachés"


class MediaCategory(DateUtil):
    name = models.CharField(max_length=255, null=True, verbose_name="Nom catégorie")

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = "Categorie"
        verbose_name_plural = "Categories"
