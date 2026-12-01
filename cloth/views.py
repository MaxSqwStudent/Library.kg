from django.shortcuts import render

from cloth.models import Cloth, Buyer

def cloth_view(request):
    if request.method == "GET":
        cloth = Cloth.objects.all()
    return render(request, "cloth_list.html", {"cloth": cloth})

