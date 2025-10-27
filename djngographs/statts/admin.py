from django.contrib import admin

# Register your models here.
from . models import MNOStatistic, DeliveryStatus

admin.site.register(MNOStatistic)
admin.site.register(DeliveryStatus)