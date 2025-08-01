from store.models import MenProduct, WomenProduct, ChildrenProduct, Accessory
from langchain.schema import Document

def load_all_products_as_documents():
    documents = []

    for model in [MenProduct, WomenProduct, ChildrenProduct]:
        for product in model.objects.all():
            documents.append(
                Document(
                    page_content=f"{product.name}: {product.description}. Price: ${product.price}, Size: {product.size}, Color: {product.color}",
                    metadata={
                        "category": model.__name__,
                        "name": product.name,
                        "price": float(product.price),
                        "size": product.size,
                        "color": product.color,
                        "image": product.image.url if product.image else None,
                    }
                )
            )

    for accessory in Accessory.objects.all():
        documents.append(
            Document(
                page_content=f"{accessory.name}: {accessory.description}. Type: {accessory.accessory_type}, Price: ${accessory.price}, Color: {accessory.color}, Material: {accessory.material}",
                metadata={
                    "category": "Accessory",
                    "name": accessory.name,
                    "price": float(accessory.price),
                    "type": accessory.accessory_type,
                    "color": accessory.color,
                    "material": accessory.material,
                    "image": accessory.image.url if accessory.image else None,
                }
            )
        )

    return documents
