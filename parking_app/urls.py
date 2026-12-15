
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.urls import reverse_lazy

urlpatterns = [
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html',
            redirect_authenticated_user=True
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'category/',
         views.category_list,
         name='category_list'
    ),

    path(
    'category/edit/<int:id>/',
    views.category_edit,
    name='category_edit'
    ),

    path(
    'category/status/<int:id>/',
    views.category_toggle_status,
    name='category_toggle_status'
    ),

    path(
    'category/delete/<int:id>/',
    views.category_delete,
    name='category_delete'
    ),
    path(
    'vehicle-entry/',
    views.vehicle_entry,
    name='vehicle_entry'
    ),
    path(
    'manage-vehicles/',
    views.manage_vehicles,
    name='manage_vehicles'
    ),

    path(
    'manage-vehicles/<int:vehicle_id>/done/',
    views.mark_vehicle_departed,
    name='mark_vehicle_departed'
   ),
   path(
    'search/',
    views.search_vehicle,
    name='search_vehicle'
   ),
   path(
    'reports/',
    views.reports,
    name='reports'
   ),
   path(
    'account-setting/',
    auth_views.PasswordChangeView.as_view(
        template_name='registration/password_change_form.html',
        success_url=reverse_lazy('password_change_done')
    ),
    name='password_change'
    ),

    path(
    'account-setting/done/',
    auth_views.PasswordChangeDoneView.as_view(
        template_name='registration/password_change_done.html'
        ),
    name='password_change_done'
    ),
]
