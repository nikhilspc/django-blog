from django.test import TestCase
from .models import Category

class CategoryModelTest(TestCase):

    def test_category_creation(self):
        category = Category.objects.create(
            name="Technology",
            slug="technology"
        )

        self.assertEqual(category.name, "Technology")
        self.assertEqual(category.slug, "technology")