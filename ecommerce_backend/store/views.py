from rest_framework import generics
from .models import MenProduct, WomenProduct, ChildrenProduct, Accessory
from .serializers import MenProductSerializer, WomenProductSerializer, ChildrenProductSerializer, AccessorySerializer
from django.http import JsonResponse                # For returning JSON responses
from django.views.decorators.csrf import csrf_exempt # To allow POST requests without CSRF token (during dev)
import json                                         # To parse JSON body from the request
from .langchain_bot import get_chatbot_response     # Your custom function to handle chatbot logic


class MenProductList(generics.ListAPIView):
    queryset = MenProduct.objects.all()
    serializer_class = MenProductSerializer

class WomenProductList(generics.ListAPIView):
    queryset = WomenProduct.objects.all()
    serializer_class = WomenProductSerializer

class ChildrenProductList(generics.ListAPIView):
    queryset = ChildrenProduct.objects.all()
    serializer_class = ChildrenProductSerializer

class AccessoryList(generics.ListAPIView):
    queryset = Accessory.objects.all()
    serializer_class = AccessorySerializer

@csrf_exempt
def chatbot_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_input = data.get("message")

        if not user_input:
            return JsonResponse({"error": "No message provided"}, status=400)

        response = get_chatbot_response(user_input, request.session)

        return JsonResponse({"response": response})


def search_products(request):
    query = request.GET.get('q', '')
    results = []

    if query:
        # Filter across all product models by name
        men = MenProduct.objects.filter(name__icontains=query)
        women = WomenProduct.objects.filter(name__icontains=query)
        kids = ChildrenProduct.objects.filter(name__icontains=query)
        accessories = Accessory.objects.filter(name__icontains=query)

        # Combine results
        for item in men:
            results.append({
                "id": item.id,
                "name": item.name,
                "price": str(item.price),
                "category": "Men",
                "image": item.image.url if item.image else None
            })
        for item in women:
            results.append({
                "id": item.id,
                "name": item.name,
                "price": str(item.price),
                "category": "Women",
                "image": item.image.url if item.image else None
            })
        for item in kids:
            results.append({
                "id": item.id,
                "name": item.name,
                "price": str(item.price),
                "category": "Kids",
                "image": item.image.url if item.image else None
            })
        for item in accessories:
            results.append({
                "id": item.id,
                "name": item.name,
                "price": str(item.price),
                "category": "Accessories",
                "image": item.image.url if item.image else None
            })

    return JsonResponse(results, safe=False)