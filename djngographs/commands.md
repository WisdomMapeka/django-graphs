from stats.models import MNOStatistic, DeliveryStatus

# October Data
MNOStatistic.objects.bulk_create([
    MNOStatistic(name="Econet", count=72958, month="October"),
    MNOStatistic(name="Telecel", count=2031, month="October"),
    MNOStatistic(name="Netone", count=11, month="October"),
])

DeliveryStatus.objects.bulk_create([
    DeliveryStatus(status="Delivered", count=71385, month="October"),
    DeliveryStatus(status="Unknown", count=3551, month="October"),
    DeliveryStatus(status="Pending", count=64, month="October"),
])

# Add another month (optional)
MNOStatistic.objects.bulk_create([
    MNOStatistic(name="Econet", count=70200, month="September"),
    MNOStatistic(name="Telecel", count=1990, month="September"),
    MNOStatistic(name="Netone", count=15, month="September"),
])
DeliveryStatus.objects.bulk_create([
    DeliveryStatus(status="Delivered", count=68900, month="September"),
    DeliveryStatus(status="Unknown", count=3200, month="September"),
    DeliveryStatus(status="Pending", count=78, month="September"),
])

Open in browser:
👉 /zabma-report/

Download PNG:
👉 /zabma-report/?export=png

Download Excel:
👉 /zabma-report/?export=excel