# Import the base class for custom authentication backends
from django.contrib.auth.backends import BaseBackend
# Import a shortcut to get the currently active User model (in case you use a custom user model)
from django.contrib.auth import get_user_model

# Get the custom user model that is set in AUTH_USER_MODEL in settings.py
CustomUser = get_user_model()


# Define a custom authentication backend that uses email instead of username
class EmailBackend(BaseBackend):
    # The authenticate method is called when a user tries to log in
    # Django will pass request, username, and password here
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Try to fetch the user using their email address
            # username here actually holds the email value
            user = CustomUser.objects.get(email=username)
        except CustomUser.DoesNotExist:
            # If no user with that email exists, authentication fails
            return None
        
        # If the user is found, check the password using Django’s built-in method
        if user.check_password(password):  
            # Password is correct → return the user object (login successful)
            return user
        
        # Password didn’t match → authentication fails
        return None
    
    # This method is required by Django for session management
    # It retrieves a user object given their primary key (user_id)
    def get_user(self, user_id):
        try:
            # Try to fetch the user from the DB by their primary key
            return CustomUser.objects.get(pk=user_id)
        except CustomUser.DoesNotExist:
            # If user doesn’t exist (maybe deleted), return None
            return None
