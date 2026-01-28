from django.test import TestCase, Client
from django.urls import reverse
from .models import NewsletterSubscriber

class NewsletterTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('home:subscribe')

    def test_subscribe_success(self):
        """Test valid subscription"""
        response = self.client.post(self.url, {'email': 'test@example.com'})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'success', 'message': 'Thank you for subscribing!'})
        self.assertTrue(NewsletterSubscriber.objects.filter(email='test@example.com').exists())

    def test_subscribe_duplicate(self):
        """Test duplicate subscription"""
        NewsletterSubscriber.objects.create(email='test@example.com')
        response = self.client.post(self.url, {'email': 'test@example.com'})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'success', 'message': 'You are already subscribed!'})

        """Test invalid email"""
        response = self.client.post(self.url, {'email': 'not-an-email'})
        # Re-checking view logic: return JsonResponse(..., status=400)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()['status'], 'error')

    def test_get_not_allowed(self):
        """Test GET request is not allowed"""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 405)
