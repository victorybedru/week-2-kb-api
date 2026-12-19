
from django.db import connection, reset_queries
from django.db import models
from documents.models import Document


# =====================================
# 1. UNOPTIMIZED QUERY
# =====================================

reset_queries()

documents = Document.objects.all()[:100]

for document in documents:
    print(
        document.title,
        document.author.username,
        document.category.name if document.category else "No category",
        list(document.tags.all())
    )

print("Unoptimized query count:", len(connection.queries))


# =====================================
# 2. OPTIMIZED QUERY
# =====================================

reset_queries()

documents = Document.objects.select_related(
    "author",
    "category"
).prefetch_related(
    "tags"
)[:100]

for document in documents:
    print(
        document.title,
        document.author.username,
        document.category.name if document.category else "No category",
        list(document.tags.all())
    )

print("Optimized query count:", len(connection.queries))
