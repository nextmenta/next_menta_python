from django.test import TestCase, Client
from django.urls import reverse
from .models import ContactMessage

class ContactTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('home:contact')

    def test_contact_page_loads(self):
        """Test the contact page loads successfully"""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Contact Us')
        self.assertContains(response, 'Send Message')

    def test_contact_form_submission(self):
        """Test valid contact form submission"""
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john@example.com',
            'company': 'Tech Corp',
            'phone': '1234567890',
            'service_interest': 'cloud',
            'message': 'This is a test message.'
        }
        response = self.client.post(self.url, data, follow=True)
        
        # Should redirect after success and show message
        self.assertRedirects(response, self.url)
        self.assertContains(response, 'Your message has been sent successfully')
        
        # Check database
        self.assertEqual(ContactMessage.objects.count(), 1)
        
        message = ContactMessage.objects.first()
        self.assertEqual(message.first_name, 'John')
        self.assertEqual(message.email, 'john@example.com')
        self.assertEqual(message.service_interest, 'cloud')

    def test_invalid_submission(self):
        """Test invalid submission (missing required fields)"""
        data = {
            'first_name': '', # Missing
            'email': 'invalid-email'
        }
        response = self.client.post(self.url, data)
        
        self.assertEqual(response.status_code, 200) # Should show form with errors
        self.assertEqual(ContactMessage.objects.count(), 0)
        
        form = response.context['form']
        self.assertTrue(form.errors)
        self.assertIn('first_name', form.errors)
        self.assertEqual(form.errors['first_name'][0], 'This field is required.')
