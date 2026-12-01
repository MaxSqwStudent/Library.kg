from django.shortcuts import render, get_object_or_404

from myShop.models import Product

def product_list_view(request):
    if request.method == "GET":
        product_list = Product.objects.all()
    return render(request, "product_list.html", {"product_list": product_list})

def product_detail_view(request, id):
    if request.method == "GET":
        product_id = get_object_or_404(Product, id=id)
    return render(request, "product_detail.html", {"p_id": product_id})