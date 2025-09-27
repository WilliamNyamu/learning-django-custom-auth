from django.contrib.auth.backends import BaseBackend
from django.contrib.auth import get_user_model

# Get the custom user model that's currently active.
CustomUser = get_user_model()

class EmailBackend(BaseBackend):
    """
    A custom authentication backend that authenticates users using their email address.
    """
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Look up the user by email instead of username
            user = CustomUser.objects.get(email=username)
        except CustomUser.DoesNotExist:
            return None # Authentication failed

        if user.check_password(password):
            return user # Authentication successful
        return None # Authentication failed

    def get_user(self, user_id):
        try:
            return CustomUser.objects.get(pk=user_id)
        except CustomUser.DoesNotExist:
            return None
        
