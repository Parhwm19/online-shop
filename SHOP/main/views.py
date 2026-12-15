from django.shortcuts import render, get_object_or_404, redirect
from products.models import Product, Category
from orders.forms import CartAddForm
from django.contrib import messages
from django.views import View
from . import tasks

# Create your views here.
class HomeView(View):
    def get(self, request, category_slug=None):
        product = Product.objects.filter(available=True)
        categories = Category.objects.all()

        if category_slug:
            category = get_object_or_404(
                Category,
                slug=category_slug
            )
            product = product.filter(category=category)

        return render(
            request,
            'main/index.html',
            {
                'product': product,
                'categories': categories
            }
        )

class ProductDetailView(View):
    def get(self, request, slug):
        product = get_object_or_404(
            Product,
            slug=slug,)
        form = CartAddForm()
        return render(
            request,
            'main/detail.html',
            {'product':product,
                    'form':form})

class BucketHomeView(View):
    template_name = 'main/bucket.html'

    def get(self, request):
        objects = tasks.get_all_bucket_objects()
        return render(
            request,
            self.template_name,
            {'objects':objects}
        )

class DeleteBucketObjectView(View):
    def get(self, request, key):
        tasks.delete_object_task.delay(key)
        messages.success(request, 'Your Object Will Be Deleted Soon..!')
        return redirect('main_app:bucket')

class DownloadBucketObjectView(View):
    def get(self, request, key):
        tasks.download_object_task.delay(key)
        messages.success(request, 'Your Object Will Be Downloaded Soon..!')
        return redirect('main_app:bucket')

