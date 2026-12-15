from products.models import Product

CART_SESSION_ID = 'user_cart'


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_ID)
        if not cart:
            cart = self.session[CART_SESSION_ID] = {}
        self.cart =cart

    def __iter__(self):
        products = Product.objects.filter(id__in=self.cart.keys())
        cart = {}
        for product in products:
            item = self.cart[str(product.id)].copy()
            item['product'] = product
            item['price'] = int(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            cart[str(product.id)] = item
        yield from cart.values()

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def add(self, request, product, quantity):
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity':0,
                'price':str(product.price)
            }
        self.cart[product_id]['quantity'] += quantity
        self.save()

    def remove(self, product):
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def save(self):
        self.session.modified = True

    def get_total_price(self):
        return sum(item['total_price'] for item in self)