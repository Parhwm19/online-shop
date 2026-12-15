from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):

    def create_user(self, full_name, email, phone_number, password):

        if not full_name:
            raise ValueError('You Must Have Full_Name..!')

        if not email:
            raise ValueError('You Must Have Email..!')

        if not phone_number:
            raise ValueError('You Must Have Phone_Number')

        user = self.model(

            full_name=full_name,
            email = self.normalize_email(email),
            phone_number = phone_number,

        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, full_name, email, phone_number, password):
        user = self.model(

            full_name=full_name,
            email = self.normalize_email(email),
            phone_number = phone_number,

        )
        user.set_password(password)
        user.is_admin = True
        user.save(using=self._db)
        return user
        