from django.test import SimpleTestCase
from django.urls import reverse


class PublicPageTests(SimpleTestCase):
    def test_public_pages_render(self):
        routes = (
            'home',
            'news',
            'management',
            'about',
            'contacts',
            'branches_list',
            'london',
            'paris',
        )

        for route in routes:
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertEqual(response.status_code, 200)
