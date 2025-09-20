from django.urls import path
from . import views
app_name = "main"

urlpatterns = [
    path('', views.index , name="index-page"),
    path('about', views.about_view, name="about-view"),
    path('contact', views.contact_view, name='contact-view'),
    path('login', views.login_view, name="login-view"),
    path('logout', views.logout_view, name="logout-view"),
    path('customer', views.get_customer, name='get-customer'),
    path('customer/<int:pk>/delete', views.customer_delete, name="customer-delete"),
    path('customer/<int:pk>/update', views.customer_update, name="customer-update"),
    path('generate', views.get_generate_key, name="get-generate-key"),
    path('generate/create', views.generate_key, name="generate-key"),
    path('generate/<int:pk>/delete', views.generate_key_delete, name="generate-key-delete"),
    path('download/<int:pk>', views.key_download, name="key-download")
]