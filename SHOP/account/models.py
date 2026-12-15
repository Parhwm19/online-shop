from django.contrib.auth.base_user import AbstractBaseUser
from . manager import UserManager
from django.db import models



# Create your models here.
class MyUser(AbstractBaseUser):

    full_name = models.CharField(max_length=25)
    email = models.EmailField(max_length=40)
    phone_number = models.CharField(max_length=11, unique=True)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    objects = UserManager()
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ('full_name', 'email')

    def __str__(self):
        return (f'{self.email} {self.phone_number}'
                f'{self.is_active} {self.is_admin}')

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin

class OtpCode(models.Model):
    phone_number = models.CharField(max_length=11)
    code = models.PositiveIntegerField()
    created = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.phone_number} {self.code} {self.created}'
