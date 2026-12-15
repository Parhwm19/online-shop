from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls', namespace='main_app')),
    path('account/', include('account.urls', namespace='account_app')),
    path('orders/', include('orders.urls', namespace='orders_app'))
]
