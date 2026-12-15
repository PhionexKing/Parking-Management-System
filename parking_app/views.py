
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.db.models.deletion import ProtectedError
from uuid import uuid4
from django.utils import timezone
from .forms import CategoryForm, VehicleForm
from django.views.decorators.http import require_POST
from datetime import timedelta
from django.db.models import Count, Q
from django.db.models.functions import TruncDate
from .models import Category, Vehicle
from .forms import CategoryForm


# Dashboard
@login_required
def dashboard(request):

    vehicles_parked = Vehicle.objects.filter(
        status='Parked'
    ).count()

    departed_vehicles = Vehicle.objects.filter(
        status='Departed'
    ).count()

    available_category = Category.objects.filter(
        status='Active'
    ).count()

    total_earning = Vehicle.objects.filter(
        status='Departed'
    ).aggregate(
        total=Sum('parking_charge')
    )['total'] or 0

    total_records = Vehicle.objects.count()

    total_parking_slots = Category.objects.filter(
        status='Active'
    ).aggregate(
        total=Sum('vehicle_limit')
    )['total'] or 0

    context = {
        'vehicles_parked': vehicles_parked,
        'departed_vehicles': departed_vehicles,
        'available_category': available_category,
        'total_earning': total_earning,
        'total_records': total_records,
        'total_parking_slots': total_parking_slots,
    }

    return render(request, 'dashboard.html', context)


# Category Management
@login_required
def category_list(request):

    if request.method == 'POST':

        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('category_list')

    else:
        form = CategoryForm()

    categories = Category.objects.all().order_by('id')

    context = {
        'form': form,
        'categories': categories,
    }

    return render(request, 'category.html', context)

# Edit Category
@login_required
def category_edit(request, id):

    category = get_object_or_404(Category, id=id)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)

        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully.')
            return redirect('category_list')

    else:
        form = CategoryForm(instance=category)

    context = {
        'form': form,
        'category': category,
    }

    return render(request, 'category_edit.html', context)


# Activate / Deactivate Category
@login_required
def category_toggle_status(request, id):

    category = get_object_or_404(Category, id=id)

    if request.method == 'POST':

        if category.status == 'Active':
            category.status = 'Inactive'
            messages.success(request, 'Category deactivated successfully.')
        else:
            category.status = 'Active'
            messages.success(request, 'Category activated successfully.')

        category.save()

    return redirect('category_list')


# Delete Category
@login_required
def category_delete(request, id):

    category = get_object_or_404(Category, id=id)

    if request.method == 'POST':

        try:
            category.delete()
            messages.success(request, 'Category deleted successfully.')

        except ProtectedError:
            messages.error(
                request,
                'This category cannot be deleted because vehicles are linked to it.'
            )

    return redirect('category_list')


# Vehicle Entry
@login_required
def vehicle_entry(request):

    if request.method == 'POST':

        form = VehicleForm(request.POST)

        if form.is_valid():

            category = form.cleaned_data['category']

            # Count currently parked vehicles in this category
            parked_count = Vehicle.objects.filter(
                category=category,
                status='Parked'
            ).count()

            # Check parking capacity
            if parked_count >= category.vehicle_limit:

                form.add_error(
                    'category',
                    'Parking limit reached for this vehicle category.'
                )

            else:

                # Save vehicle details
                vehicle = form.save(commit=False)

                # Generate unique receipt number
                vehicle.receipt_no = (
                    'PARK-' +
                    timezone.now().strftime('%Y%m%d%H%M%S') +
                    '-' +
                    uuid4().hex[:6].upper()
                )

                # Get parking charge from selected category
                vehicle.parking_charge = category.parking_charge

                vehicle.status = 'Parked'
                vehicle.save()

                messages.success(
                    request,
                    'Vehicle added successfully. Receipt No: '
                    + vehicle.receipt_no
                )

                return redirect('vehicle_entry')

    else:
        form = VehicleForm()

    # Get active categories and their parking limits
    categories = Category.objects.filter(status='Active')

    category_limits = []

    for category in categories:

        parked_count = Vehicle.objects.filter(
            category=category,
            status='Parked'
        ).count()

        category_limits.append({
            'category': category,
            'parked_count': parked_count,
            'remaining': max(
                category.vehicle_limit - parked_count,
                0
            ),
        })

    # Display currently parked vehicles
    current_vehicles = Vehicle.objects.filter(
        status='Parked'
    ).select_related('category').order_by('-arrival_time')

    context = {
        'form': form,
        'category_limits': category_limits,
        'current_vehicles': current_vehicles,
    }

    return render(request, 'vehicle_entry.html', context)

# Manage Vehicles
@login_required
def manage_vehicles(request):

    vehicles = Vehicle.objects.select_related(
        'category'
    ).order_by('-arrival_time')

    context = {
        'vehicles': vehicles,
    }

    return render(request, 'manage_vehicles.html', context)


# Mark Vehicle as Departed
@login_required
@require_POST
def mark_vehicle_departed(request, vehicle_id):

    vehicle = get_object_or_404(
        Vehicle,
        id=vehicle_id
    )

    if vehicle.status == 'Parked':

        vehicle.status = 'Departed'
        vehicle.departure_time = timezone.now()

        vehicle.save(
            update_fields=['status', 'departure_time']
        )

        messages.success(
            request,
            'Vehicle marked as departed successfully.'
        )

    else:

        messages.warning(
            request,
            'This vehicle has already departed.'
        )

    return redirect('manage_vehicles')

# Search Vehicles
@login_required
def search_vehicle(request):

    vehicle_number = request.GET.get('vehicle_no', '')

    vehicles = []

    if vehicle_number:

        vehicles = Vehicle.objects.filter(
            vehicle_no__icontains=vehicle_number
        ).select_related(
            'category'
        ).order_by('-arrival_time')

    context = {
        'vehicle_number': vehicle_number,
        'vehicles': vehicles,
    }

    return render(request, 'search.html', context)


# Reports - Last 10 Days
@login_required
def reports(request):

    today = timezone.localdate()
    start_date = today - timedelta(days=9)

    daily_reports = Vehicle.objects.filter(
        arrival_time__date__gte=start_date,
        arrival_time__date__lte=today
    ).annotate(
        report_date=TruncDate('arrival_time')
    ).values(
        'report_date'
    ).annotate(
        total_vehicles=Count('id'),
        parked_vehicles=Count(
            'id',
            filter=Q(status='Parked')
        ),
        departed_vehicles=Count(
            'id',
            filter=Q(status='Departed')
        ),
        total_earning=Sum(
            'parking_charge',
            filter=Q(status='Departed')
        )
    )

    # Convert database results into a dictionary
    report_data = {
        item['report_date']: item
        for item in daily_reports
    }

    # Prepare all 10 dates
    reports_list = []

    for day in range(10):

        current_date = start_date + timedelta(days=day)

        data = report_data.get(current_date, {})

        reports_list.append({
            'date': current_date,
            'total_vehicles': data.get('total_vehicles', 0),
            'parked_vehicles': data.get('parked_vehicles', 0),
            'departed_vehicles': data.get('departed_vehicles', 0),
            'total_earning': data.get('total_earning') or 0,
        })

    context = {
        'reports_list': reports_list,
        'start_date': start_date,
        'today': today,
    }

    return render(request, 'reports.html', context)
