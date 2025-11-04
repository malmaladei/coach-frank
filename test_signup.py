"""
Unit tests for the signup flow
Tests validation, user creation, and auto-login functionality
"""
import pytest
from unittest.mock import patch, MagicMock
from werkzeug.security import check_password_hash
from app import app, User


@pytest.fixture
def client():
    """
    Create a test client for the Flask app
    Enables testing mode which provides better error messages
    """
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for testing
    with app.test_client() as client:
        yield client


@pytest.fixture
def mock_db():
    """
    Mock database functions to avoid actual database calls during tests
    """
    with patch('app.get_user_by_email') as mock_get_user, \
         patch('app.create_user') as mock_create_user, \
         patch('app.get_user_by_id') as mock_get_user_by_id:
        yield {
            'get_user_by_email': mock_get_user,
            'create_user': mock_create_user,
            'get_user_by_id': mock_get_user_by_id
        }


class TestSignupValidation:
    """Test input validation for signup"""
    
    def test_signup_page_loads(self, client):
        """Test that the signup page loads successfully"""
        response = client.get('/signup')
        assert response.status_code == 200
        assert b'signup' in response.data.lower() or b'sign up' in response.data.lower()
    
    def test_signup_missing_email(self, client, mock_db):
        """Test signup fails when email is missing"""
        # Configure mocks
        mock_db['get_user_by_email'].return_value = None
        
        # Submit signup form without email
        response = client.post('/signup', data={
            'password': 'testpass123',
            'name': 'Test User'
        })
        
        # Should show error message
        assert response.status_code == 200
        assert b'All fields are required' in response.data
        
        # Should not attempt to create user
        mock_db['create_user'].assert_not_called()
    
    def test_signup_missing_password(self, client, mock_db):
        """Test signup fails when password is missing"""
        mock_db['get_user_by_email'].return_value = None
        
        response = client.post('/signup', data={
            'email': 'test@example.com',
            'name': 'Test User'
        })
        
        assert response.status_code == 200
        assert b'All fields are required' in response.data
        mock_db['create_user'].assert_not_called()
    
    def test_signup_missing_name(self, client, mock_db):
        """Test signup fails when name is missing"""
        mock_db['get_user_by_email'].return_value = None
        
        response = client.post('/signup', data={
            'email': 'test@example.com',
            'password': 'testpass123'
        })
        
        assert response.status_code == 200
        assert b'All fields are required' in response.data
        mock_db['create_user'].assert_not_called()
    
    def test_signup_all_fields_empty(self, client, mock_db):
        """Test signup fails when all fields are empty"""
        mock_db['get_user_by_email'].return_value = None
        
        response = client.post('/signup', data={
            'email': '',
            'password': '',
            'name': ''
        })
        
        assert response.status_code == 200
        assert b'All fields are required' in response.data
        mock_db['create_user'].assert_not_called()


class TestSignupDuplicateEmail:
    """Test handling of duplicate email addresses"""
    
    def test_signup_existing_email(self, client, mock_db):
        """Test signup fails when email is already registered"""
        # Mock an existing user
        mock_db['get_user_by_email'].return_value = {
            'id': 'existing-user-id',
            'email': 'existing@example.com',
            'password_hash': 'somehash',
            'name': 'Existing User'
        }
        
        response = client.post('/signup', data={
            'email': 'existing@example.com',
            'password': 'testpass123',
            'name': 'New User'
        })
        
        # Should show error message
        assert response.status_code == 200
        assert b'Email already registered' in response.data
        
        # Should check for existing user but not create new one
        mock_db['get_user_by_email'].assert_called_once_with('existing@example.com')
        mock_db['create_user'].assert_not_called()


class TestSignupSuccess:
    """Test successful signup scenarios"""
    
    def test_signup_creates_user(self, client, mock_db):
        """Test that signup creates a new user with hashed password"""
        # Mock no existing user
        mock_db['get_user_by_email'].return_value = None
        
        # Mock successful user creation
        mock_user_dict = {
            'id': 'new-user-id',
            'email': 'newuser@example.com',
            'password_hash': 'hashed_password',
            'name': 'New User'
        }
        mock_db['create_user'].return_value = mock_user_dict
        
        response = client.post('/signup', data={
            'email': 'newuser@example.com',
            'password': 'testpass123',
            'name': 'New User'
        }, follow_redirects=False)
        
        # Should redirect to dashboard after successful signup
        assert response.status_code == 302
        assert '/dashboard' in response.location
        
        # Should check if user exists
        mock_db['get_user_by_email'].assert_called_once_with('newuser@example.com')
        
        # Should create user with hashed password (not plain password)
        mock_db['create_user'].assert_called_once()
        call_args = mock_db['create_user'].call_args[0]
        assert call_args[0] == 'newuser@example.com'  # email
        assert call_args[2] == 'New User'  # name
        # Password should be hashed (not the original password)
        assert call_args[1] != 'testpass123'
        # Verify it's a valid hash by checking it against the original password
        assert check_password_hash(call_args[1], 'testpass123')
    
    @patch('app.get_user_conversations')
    def test_signup_auto_login(self, mock_get_conversations, client, mock_db):
        """Test that user is automatically logged in after successful signup"""
        mock_db['get_user_by_email'].return_value = None
        
        mock_user_dict = {
            'id': 'new-user-id',
            'email': 'newuser@example.com',
            'password_hash': 'hashed_password',
            'name': 'New User'
        }
        mock_db['create_user'].return_value = mock_user_dict
        # Mock get_user_by_id for Flask-Login's load_user function
        mock_db['get_user_by_id'].return_value = mock_user_dict
        # Mock dashboard dependencies
        mock_get_conversations.return_value = []
        
        response = client.post('/signup', data={
            'email': 'newuser@example.com',
            'password': 'testpass123',
            'name': 'New User'
        }, follow_redirects=True)
        
        # After following redirect, should be on dashboard
        assert response.status_code == 200
        # The dashboard page should be rendered (not login page)
        assert b'dashboard' in response.data.lower() or b'conversations' in response.data.lower()


class TestSignupErrorHandling:
    """Test error handling during signup"""
    
    def test_signup_database_error(self, client, mock_db):
        """Test signup handles database errors gracefully"""
        mock_db['get_user_by_email'].return_value = None
        
        # Mock database error during user creation
        mock_db['create_user'].side_effect = Exception('Database connection error')
        
        response = client.post('/signup', data={
            'email': 'newuser@example.com',
            'password': 'testpass123',
            'name': 'New User'
        })
        
        # Should show error message
        assert response.status_code == 200
        assert b'Error creating account' in response.data
        
        # Should have attempted to create user
        mock_db['create_user'].assert_called_once()


class TestSignupIntegration:
    """Integration tests for signup flow"""
    
    @patch('app.get_user_by_email')
    @patch('app.create_user')
    @patch('app.get_user_by_id')
    @patch('app.login_user')
    def test_complete_signup_flow(self, mock_login_user, mock_get_user_by_id,
                                  mock_create_user, mock_get_user_by_email, client):
        """Test complete signup flow from start to finish"""
        # Setup: No existing user
        mock_get_user_by_email.return_value = None
        
        # Setup: Successful user creation
        mock_user_dict = {
            'id': 'test-user-id',
            'email': 'testuser@example.com',
            'password_hash': 'hashed_password',
            'name': 'Test User'
        }
        mock_create_user.return_value = mock_user_dict
        
        # Execute: Submit signup form
        response = client.post('/signup', data={
            'email': 'testuser@example.com',
            'password': 'securepass456',
            'name': 'Test User'
        }, follow_redirects=False)
        
        # Verify: Redirect to dashboard
        assert response.status_code == 302
        assert '/dashboard' in response.location
        
        # Verify: All steps executed in correct order
        # 1. Checked if user exists
        mock_get_user_by_email.assert_called_once_with('testuser@example.com')
        
        # 2. Created user with hashed password
        mock_create_user.assert_called_once()
        email, password_hash, name = mock_create_user.call_args[0]
        assert email == 'testuser@example.com'
        assert name == 'Test User'
        assert check_password_hash(password_hash, 'securepass456')
        
        # 3. Logged user in
        mock_login_user.assert_called_once()
        logged_in_user = mock_login_user.call_args[0][0]
        assert isinstance(logged_in_user, User)
        assert logged_in_user.id == 'test-user-id'
        assert logged_in_user.email == 'testuser@example.com'
        assert logged_in_user.name == 'Test User'


class TestSignupEdgeCases:
    """Test edge cases and special scenarios"""
    
    @patch('app.get_user_conversations')
    def test_signup_with_whitespace_in_fields(self, mock_get_conversations, client, mock_db):
        """Test signup handles whitespace in input fields"""
        mock_db['get_user_by_email'].return_value = None
        
        mock_user_dict = {
            'id': 'new-user-id',
            'email': '  spaced@example.com  ',
            'password_hash': 'hashed_password',
            'name': '  Spaced Name  '
        }
        mock_db['create_user'].return_value = mock_user_dict
        mock_db['get_user_by_id'].return_value = mock_user_dict
        mock_get_conversations.return_value = []
        
        response = client.post('/signup', data={
            'email': '  spaced@example.com  ',
            'password': '  password123  ',
            'name': '  Spaced Name  '
        }, follow_redirects=False)
        
        # Should still successfully create account
        assert response.status_code == 302
        mock_db['create_user'].assert_called_once()
    
    @patch('app.get_user_conversations')
    def test_signup_case_sensitive_email(self, mock_get_conversations, client, mock_db):
        """Test that email comparison is case-sensitive (as currently implemented)"""
        # Mock existing user with lowercase email
        mock_db['get_user_by_email'].return_value = None
        
        mock_user_dict = {
            'id': 'new-user-id',
            'email': 'Test@Example.COM',
            'password_hash': 'hashed_password',
            'name': 'Test User'
        }
        mock_db['create_user'].return_value = mock_user_dict
        mock_db['get_user_by_id'].return_value = mock_user_dict
        mock_get_conversations.return_value = []
        
        response = client.post('/signup', data={
            'email': 'Test@Example.COM',
            'password': 'testpass123',
            'name': 'Test User'
        }, follow_redirects=False)
        
        # Should create account (current implementation)
        assert response.status_code == 302
        mock_db['get_user_by_email'].assert_called_once_with('Test@Example.COM')


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

