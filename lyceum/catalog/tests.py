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

        response = Client().get('/catalog/1.5/')
        self.assertEqual(response.status_code, 200)

        response = Client().get('/catalog/-1/')
        self.assertEqual(response.status_code, 200)

        response = Client().get('/catalog/123-456-789/')
        self.assertEqual(response.status_code, 200)

        response = Client().get('/catalog/test-1/')
        self.assertEqual(response.status_code, 200)

        response = Client().get('/catalog/a4/')
        self.assertEqual(response.status_code, 200)

        response = Client().get('/catalog/string/')
        self.assertEqual(response.status_code, 404)

        response = Client().get('/catalog/10.A/')
        self.assertEqual(response.status_code, 404)

        response = Client().get('/catalog/-F/')
        self.assertEqual(response.status_code, 404)

        response = Client().get('/catalog/123-abc/')
        self.assertEqual(response.status_code, 404)

        response = Client().get('/catalog/4a/')
        self.assertEqual(response.status_code, 404)
