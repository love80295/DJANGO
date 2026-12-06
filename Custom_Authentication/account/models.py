from django.db import models
from django.contrib.auth.models import BaseUserManager , AbstractBaseUser
# Create your models here.
class UserManger(BaseUserManager) :
    def create_user(self , email , password=None) :
        # create and save the user with the given password
        if not email :
            raise ValueError('user must have valid email')
        user  = self.model(email = self.normalize_email(email))
        user.set_password(password)
        user.save(using = self._db)
        return user
    def create_superuser(self , email , password=None , **extra_fields) :
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser" , True)
        if extra_fields.get("is_staff") is not True :
            raise ValueError('plese be staff 1st')
        if extra_fields.get("is_superuser") is not True :
            raise ValueError('you are not a admin')
        user = self.create_user(email , password)
        user.is_staff = True
        user.is_superuser = True
        user.is_customer = True
        user.is_seller = True
        user.save(using = self._db)
class User(AbstractBaseUser) :
    email = models.EmailField(max_length=255 , unique=True)
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=True)
    is_seller = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def has_perm(self, perm, obj=None):
     return True


    def has_module_perms(self, app_label):
     return True

    objects = UserManger()

    USERNAME_FIELD = 'email'
