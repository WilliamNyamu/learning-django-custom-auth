from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager

# Create your models here.

class CustomUserManager(UserManager):
    """
    Custom manager that uses email as the primary identifier for authentication instead
    of a username
    """
    # Unlike the default manual, this instruction starts with email as the primary ingredient
    # We override the create_user method to handle user creation
    def create_user(self, email, password=None, **extra_fields):
        # A quality control check to ensure email is not empty
        if not email:
            raise ValueError("Email has to be set!")
        # Standardize the email address (e.g., lowercase the domain)
        email = self.normalize_email(email)
        # self.model is a reference to the CustomUser model that this manager is attached to
        # Takes the sanitized email and any other provided information and begins constructing a new user object
        user = self.model(email=email, **extra_fields)
        # A security step that ensures passwords are hashed
        user.set_password(password)
        # Saves the new user object to the database
        user.save(using=self._db)
        return user
    
    # special administrator account
    # We override the create_superuser method to handle superuser creation
    def create_superuser(self, email, password=None, **extra_fields):

        # Stamps special authorization codes onto the user's file.
        # This ensures the new user is an admin.
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        
        # Verification checks to confirm the authorization codes were properly stamped
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
            
        # Instead of repeating the entire user creation process, this method simply calls 
        # the create_user method, reusing logic and ensuring efficiency (DRY principle)
        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractUser):
    # This inherits from AbstractUser and allows us to add or modify fields.
    # The email field is the unique identifier for our custom user model.
    email = models.EmailField(unique=True) 
    # Optional fields for storing user profile information.
    date_of_birth = models.DateField(blank=True, null=True)
    profile_photo = models.ImageField(blank=True, null=True, upload_to="profile/")

    # We keep the username field, but since we're using email for authentication,
    # we make it non-unique so it doesn't conflict with our email-based login.
    username = models.CharField(max_length=150, unique=False, blank=True)

    # We must explicitly set the manager to our custom manager
    # This tells Django to use CustomUserManager for all user-related operations
    objects = CustomUserManager()

    # This is the most crucial setting. It tells Django to use the 'email' field
    # as the unique identifier for authentication, instead of the default 'username'.
    USERNAME_FIELD = 'email'
    # This tells the 'createsuperuser' command to prompt for the username as well as the email
    REQUIRED_FIELDS = ['username']