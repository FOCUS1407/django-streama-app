from django.db import models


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


class Abonnement(DateUtil):
    FORFAIT_PRIX = ((1, 30_000), (2, 35_000))

    period_debut = models.DateTimeField(null=False, blank=False)
    type_forfait = models.IntegerField(choices=FORFAIT_PRIX, default=0)
    is_active = models.BooleanField(default=False)

    def period_fin(self):
        # A faire
        pass


class Serie(DateUtil, Description):
    name = models.CharField(max_length=255, null=True)


class Episode(DateUtil, Description):
    file = models.FileField(null=True)
    serie = models.ForeignKey(
        to=Serie,
        on_delete=models.CASCADE,
    )


class Film(DateUtil, Description):
    file = models.FileField(null=True)


90269863
