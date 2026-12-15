
from django.db import models


class Category(models.Model):

    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]

    parking_area_no = models.CharField(max_length=100)
    vehicle_type = models.CharField(max_length=100)
    vehicle_limit = models.PositiveIntegerField()
    parking_charge = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='Active'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.vehicle_type

    class Meta:
        db_table = 'category'


class Vehicle(models.Model):

    STATUS_CHOICES = [
        ('Parked', 'Parked'),
        ('Departed', 'Departed'),
    ]

    vehicle_no = models.CharField(max_length=200)
    receipt_no = models.CharField(max_length=30, unique=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='vehicles'
    )

    parking_charge = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='Parked'
    )

    arrival_time = models.DateTimeField(auto_now_add=True)
    departure_time = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.vehicle_no

    class Meta:
        db_table = 'add_vehicle'
