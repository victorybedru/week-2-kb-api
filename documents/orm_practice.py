
from django.db.models import Count, Q, F, Avg
from documents.models import Document, Category


# ==========================================
# BASIC ORM QUERIES
# ==========================================

# 1. Retrieve all documents
all_documents = Document.objects.all()
print("Total documents:", all_documents.count())


# 2. Retrieve published documents
published_documents = Document.objects.filter(is_published=True)
print("Published documents:", published_documents.count())


# 3. Retrieve unpublished documents
unpublished_documents = Document.objects.filter(is_published=False)
print("Unpublished documents:", unpublished_documents.count())


# 4. Search documents containing Django in the title
django_documents = Document.objects.filter(title__icontains="Django")
print("Documents containing Django:", django_documents.count())


# 5. Retrieve the latest 10 documents
latest_documents = Document.objects.order_by("-created_at")[:10]
print("Latest 10 documents:", latest_documents.count())


# 6. Retrieve documents with more than 100 views
popular_documents = Document.objects.filter(views__gt=100)
print("Documents with more than 100 views:", popular_documents.count())


# 7. Retrieve documents in a specific category
category_documents = Document.objects.filter(
    category__name="Technical Support"
)
print("Technical Support documents:", category_documents.count())


# 8. Retrieve documents with zero views
zero_view_documents = Document.objects.filter(views=0)
print("Documents with zero views:", zero_view_documents.count())


# 9. Count published documents
published_count = Document.objects.filter(is_published=True).count()
print("Published document count:", published_count)


# 10. Categories with more than 5 documents
categories_with_many_documents = Category.objects.annotate(
    document_count=Count("documents")
).filter(document_count__gt=5)

print("\nCategories with more than 5 documents:")
for category in categories_with_many_documents:
    print(category.name, category.document_count)


# ==========================================
# ADVANCED ORM QUERIES
# ==========================================

# 11. Q objects: Documents with Django in title OR body
django_title_or_body = Document.objects.filter(
    Q(title__icontains="Django") | Q(body__icontains="Django")
)
print("\nDocuments containing Django in title or body:",
      django_title_or_body.count())


# 12. F expressions: Increment views by 1
Document.objects.update(views=F("views") + 1)
print("Successfully incremented views for all documents.")


# 13. Aggregate: Total documents and average views
statistics = Document.objects.aggregate(
    total_documents=Count("id"),
    average_views=Avg("views")
)

print("\nDocument statistics:")
print(statistics)


# 14. Annotate: Count documents per category
category_statistics = Category.objects.annotate(
    document_count=Count("documents")
)

print("\nDocument count per category:")
for category in category_statistics:
    print(category.name, category.document_count)
