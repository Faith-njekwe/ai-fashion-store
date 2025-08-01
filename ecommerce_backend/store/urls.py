from django.urls import path
from .views import MenProductList, WomenProductList, ChildrenProductList, AccessoryList, chatbot_view, search_products

urlpatterns = [
    path('men-products/', MenProductList.as_view(), name='men-products'),
    path('women-products/', WomenProductList.as_view(), name='women-products'),
    path('children-products/', ChildrenProductList.as_view(), name='children-products'),
    path('accessories/', AccessoryList.as_view(), name='accessories'),
    path('chatbot/', chatbot_view, name='chatbot'),
    path('search/', search_products, name='search_products'),
]
