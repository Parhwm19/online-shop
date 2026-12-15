from django.urls import path
from . import views

app_name = 'main_app'
urlpatterns = [

    path('', views.HomeView.as_view(), name='home'),
    path('bucket/', views.BucketHomeView.as_view(), name='bucket'),
    path('delete_obj/<key>', views.DeleteBucketObjectView.as_view(), name='delete_obj'),
    path('download_obj/<key>', views.DownloadBucketObjectView.as_view(), name='download_obj'),
    path('category/<slug:category_slug>/', views.HomeView.as_view(), name='category_filter'),
    path('<slug:slug>', views.ProductDetailView.as_view(), name='detail'),

]