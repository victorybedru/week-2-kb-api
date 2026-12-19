
import random

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils.text import slugify

from documents.models import Category, Tag, Document


class Command(BaseCommand):
    help = "Seed the database with sample knowledge base data"

    @transaction.atomic
    def handle(self, *args, **options):

        categories_data = [
            ("Getting Started", "Guides for new users"),
            ("Account Management", "Account and profile help"),
            ("Technical Support", "Technical troubleshooting"),
            ("Billing", "Payment and billing information"),
            ("Security", "Security and privacy guidance"),
        ]

        tags_data = [
            "django", "python", "database", "api", "authentication",
            "security", "billing", "troubleshooting", "beginner", "advanced",
        ]

        categories = [
            Category.objects.get_or_create(
                name=name,
                defaults={"description": description}
            )[0]
            for name, description in categories_data
        ]

        tags = [
            Tag.objects.get_or_create(name=name)[0]
            for name in tags_data
        ]

        User = get_user_model()
        authors = []

        for i in range(1, 6):
            author, created = User.objects.get_or_create(
                username=f"seed_author_{i}",
                defaults={"email": f"author{i}@example.com"}
            )

            if created:
                author.set_unusable_password()
                author.save()

            authors.append(author)

        # Remove documents created by an earlier run of this command.
        Document.objects.filter(
            slug__startswith="seeded-document-"
        ).delete()

        documents = []

        for i in range(1, 1001):
            title = f"Sample Knowledge Base Document {i}"

            document = Document(
                title=title,
                slug=f"seeded-document-{i}",
                body=(
                    f"This is sample document {i}. "
                    f"It explains useful information about "
                    f"{random.choice(tags).name}."
                ),
                author=random.choice(authors),
                category=random.choice(categories),
                is_published=random.choice([True, False]),
                views=random.randint(0, 500),
            )

            documents.append(document)

        Document.objects.bulk_create(documents)

        through_model = Document.tags.through
        tag_relationships = []

        for document in Document.objects.filter(
            slug__startswith="seeded-document-"
        ):
            selected_tags = random.sample(tags, k=random.randint(1, 3))

            for tag in selected_tags:
                tag_relationships.append(
                    through_model(document_id=document.id, tag_id=tag.id)
                )

        through_model.objects.bulk_create(tag_relationships)

        self.stdout.write(
            self.style.SUCCESS(
                "Successfully created 5 categories, 10 tags, "
                "5 authors, and 1,000 documents!"
            )
        )
