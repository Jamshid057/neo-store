def product_directory_path(instance, filename):
    slugs = []
    cat = instance.category
    while cat:
        slugs.insert(0, cat.slug)
        cat = cat.parent
    path = "/".join(slugs) if slugs else "uncategorized"
    return f"catalog/{path}/{filename}"
