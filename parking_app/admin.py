
from django.contrib import admin
from .models import Category, Vehicle


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'parking_area_no',
        'vehicle_type',
        'vehicle_limit',
        'parking_charge',
        'status',
    )

    list_filter = ('status', 'vehicle_type')
    search_fields = ('parking_area_no', 'vehicle_type')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'vehicle_no',
        'receipt_no',
        'category',
        'parking_charge',
        'status',
        'arrival_time',
        'departure_time',
    )

    list_filter = ('status', 'category')
    search_fields = ('vehicle_no', 'receipt_no')
