from django.shortcuts import render, get_object_or_404

from .models import Category, Product

def home_view(request):
    products = Product.objects.filter(is_active=True)
    main_categories = Category.objects.filter(parent__isnull=True)

    return render(request, "catalog/home.html", {
        "products": products,
        "categories": main_categories
    })

def category_detail_nested(request, parent_slug, slug):
    category = get_object_or_404(
        Category,
        slug=slug,
        parent__slug=parent_slug
    )

    products = Product.objects.filter(category=category, is_active=True)
    main_categories = Category.objects.filter(parent__isnull=True)

    return render(request, "catalog/category_list.html", {
        "category": category,
        "products": products,
        "categories": main_categories
    })
