
from django import forms
from .models import Category


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category

        fields = [
            'parking_area_no',
            'vehicle_type',
            'vehicle_limit',
            'parking_charge',
        ]

        labels = {
            'parking_area_no': 'Parking Area Number',
            'vehicle_type': 'Vehicle Type',
            'vehicle_limit': 'Vehicle Limit',
            'parking_charge': 'Parking Charge',
        }

        widgets = {
            'parking_area_no': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Parking Area Number'
            }),

            'vehicle_type': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Vehicle Type'
            }),

            'vehicle_limit': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Vehicle Limit',
                'min': '1'
            }),

            'parking_charge': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Parking Charge',
                'min': '0',
                'step': '0.01'
            }),
        }


from django import forms
from .models import Category, Vehicle


class VehicleForm(forms.ModelForm):

    class Meta:
        model = Vehicle

        fields = [
            'vehicle_no',
            'category',
        ]

        labels = {
            'vehicle_no': 'Vehicle Number',
            'category': 'Vehicle Type',
        }

        widgets = {
            'vehicle_no': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Vehicle Number'
            }),

            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['category'].queryset = Category.objects.filter(
            status='Active'
        )

