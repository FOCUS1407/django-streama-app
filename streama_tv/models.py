from django.db import models
from django.utils.text import slugify

import random
import string


def get_random_string(length=5) -> str:
    # choose from all lowercase letter
    letters = string.ascii_lowercase
    result_str = ''.join(random.choice(letters) for i in range(length))
    return result_str


class DateUtil(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Description(models.Model):
    image = models.ImageField(null=True)
    title = models.CharField(max_length=255, null=False)
    desc = models.TextField()

    class Meta:
        abstract = True


class Forfait(DateUtil):
    type = models.CharField(max_length=255, null=True)
    montant = models.DecimalField(decimal_places=4, max_digits=12)


class Abonnement(DateUtil):
    period_debut = models.DateTimeField(null=False, blank=False)
    forfait = models.ForeignKey(to=Forfait, null=True, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=False)


class Serie(DateUtil, Description):
    name = models.CharField(max_length=255, null=True)

    def __str__(self):
        return f'{self.name} {self.title}'


class Episode(DateUtil, Description):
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
