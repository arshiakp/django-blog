from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils.formats import date_format

from .models import Blog, Category


class BlogDetailTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username="writer")
        self.category = Category.objects.create(category_name="News")
        self.blog = Blog.objects.create(
            title="A published post",
            slug="a-published-post",
            category=self.category,
            author=self.author,
            feature_image="uploads/2026/test-image.jpg",
            short_description="Post summary",
            blog_body="Post body",
            status="Published",
        )

    def test_created_at_is_displayed(self):
        response = self.client.get(reverse("blogs", args=[self.blog.slug]))

        self.assertContains(
            response,
            f"Posted on {date_format(self.blog.created_at, 'DATETIME_FORMAT')} by {self.author}",
        )

    def test_feature_image_url_is_displayed(self):
        response = self.client.get(reverse("blogs", args=[self.blog.slug]))

        self.assertContains(response, 'src="/media/uploads/2026/test-image.jpg"')

    def test_category_post_links_to_blog_detail(self):
        response = self.client.get(
            reverse("posts_by_category", args=[self.category.id])
        )

        self.assertTemplateUsed(response, "blogs.html")
        self.assertContains(
            response,
            f'href="{reverse("blogs", args=[self.blog.slug])}"',
        )

    def test_search_matches_blog_body(self):
        response = self.client.get(reverse("search"), {"keyword": "Post body"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context["blogs"]), [self.blog])
