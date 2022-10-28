from django.test import Client, TestCase


class StaticUrlTests(TestCase):
    def test_catalog_endpoint(self):
        response = Client().get('/catalog/')
        self.assertEqual(response.status_code, 200)
        self.assertNotEqual(response.status_code, 404)

        response = Client().get('/catalog/0/')
        self.assertEqual(response.status_code, 200)

        response = Client().get('/catalog/200/')
        self.assertEqual(response.status_code, 200)

        response = Client().get('/catalog/1.2/')
        self.assertEqual(response.status_code, 404)

        response = Client().get('/catalog/-1/')
        self.assertEqual(response.status_code, 404)

        response = Client().get('/catalog/string/')
        self.assertEqual(response.status_code, 404)
