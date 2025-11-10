from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.urls import reverse
from .models import Products, Contact
import decimal

# Create your tests here.

class ProductModelTests(TestCase):
    def test_product_creation(self):
        """
        Tests that a Product can be created and its __str__ method works correctly.
        """
        product = Products.objects.create(
            name="Test Camera",
            price=decimal.Decimal("1299.99")
        )
        self.assertEqual(str(product), "Test Camera 1299.99")


class ViewTests(TestCase):
    def test_home_page_view(self):
        """
        Tests that the home page exists at the correct URL, returns a 200 status code,
        and uses the correct template.
        """
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'index.html')


class ContactFormTests(TestCase):
    def test_valid_contact_form_submission(self):
        """
        Tests that submitting the contact form with valid data creates a new
        Contact object in the database.
        """
        self.assertEqual(Contact.objects.count(), 0) # Ensure DB is empty initially

        contact_data = {
            'name': 'John Doe',
            'email': 'john.doe@example.com',
            'subject': 'Test Subject',
            'message': 'This is a test message.'
        }

        response = self.client.post(reverse('contact'), data=contact_data)

        # The current view re-renders the page, so we expect a 200
        self.assertEqual(response.status_code, 200)

        # Check that one Contact object was created
        self.assertEqual(Contact.objects.count(), 1)

        # Check that the data was saved correctly
        new_contact = Contact.objects.first()
        self.assertEqual(new_contact.name, 'John Doe')

        # Check that the success message is in the response content
        self.assertContains(response, "Success! Your message has been sent.")

    def test_invalid_contact_form_submission(self):
        """
        Tests that submitting the contact form with invalid data (e.g., bad email)
        does not create a new Contact object and shows an error.
        """
        self.assertEqual(Contact.objects.count(), 0)

        contact_data = {
            'name': 'Jane Doe',
            'email': 'not-an-email', # Invalid email
            'subject': 'Invalid Test',
            'message': 'This should fail.'
        }
        response = self.client.post(reverse('contact'), data=contact_data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Contact.objects.count(), 0) # No object should be created
        self.assertFormError(response, 'form', 'email', 'Enter a valid email address.')
