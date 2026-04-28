"""
Tests for reviewer app
"""
from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import CodeSnippet, CodeReview


class CodeSnippetTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.snippet = CodeSnippet.objects.create(
            user=self.user,
            title='Test Snippet',
            code_content='print("Hello World")',
            language='python'
        )
    
    def test_snippet_creation(self):
        self.assertEqual(self.snippet.title, 'Test Snippet')
        self.assertEqual(self.snippet.user, self.user)
    
    def test_snippet_str(self):
        self.assertEqual(str(self.snippet), 'Test Snippet')


class AuthenticationTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass')
    
    def test_login(self):
        response = self.client.post('/login/', {
            'username': 'testuser',
            'password': 'testpass'
        }, follow=True)
        self.assertEqual(response.status_code, 200)
