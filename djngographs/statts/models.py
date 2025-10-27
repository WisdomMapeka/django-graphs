from django.db import models

class MNOStatistic(models.Model):
    MONTH_CHOICES = [
        ('January', 'January'), ('February', 'February'), ('March', 'March'),
        ('April', 'April'), ('May', 'May'), ('June', 'June'),
        ('July', 'July'), ('August', 'August'), ('September', 'September'),
        ('October', 'October'), ('November', 'November'), ('December', 'December')
    ]

    name = models.CharField(max_length=50)
    count = models.IntegerField()
    month = models.CharField(max_length=20, choices=MONTH_CHOICES)

    def __str__(self):
        return f"{self.name} - {self.month}"


class DeliveryStatus(models.Model):
    MONTH_CHOICES = MNOStatistic.MONTH_CHOICES

    status = models.CharField(max_length=50)
    count = models.IntegerField()
    month = models.CharField(max_length=20, choices=MONTH_CHOICES)

    def __str__(self):
        return f"{self.status} - {self.month}"
