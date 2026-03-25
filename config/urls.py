# config/urls.py

# config/urls.py

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from users.views import index, inicio, register
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', index, name='index'),
    path('inicio/', inicio, name='inicio'),

    # LOGIN y LOGOUT (del tutorial anterior)
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # REGISTRO (nuevo)
    path('register/', register, name='register'),
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='registration/password_reset.html'
        ),
        name='password_reset'
    ),

    # Paso 2: Confirmación de que el email fue enviado
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='registration/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    # Paso 3: Formulario para nueva contraseña (enlace del email)
    path(
        'password-reset-confirm/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='registration/password_reset_confirm.html',
            post_reset_login=True,  # Login automático al cambiar contraseña
        ),
        name='password_reset_confirm'
    ),

    # Paso 4: Confirmación final
    path(
        'password-reset-complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='registration/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
    path('', include('blog.urls')),
]