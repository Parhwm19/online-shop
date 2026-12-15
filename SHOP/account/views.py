from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import UserRegisterForm, VerifyCodeForm, UserLoginForm
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import OtpCode, MyUser
from .utils import send_otp_code
from django.views import View
import random


# Create your views here.
class UserRegisterView(View):
    form_class = UserRegisterForm
    template_address = 'account/user_register.html'

    def get(self, request):
        form = self.form_class()
        return render(
            request,
            self.template_address,
            {'form': form}
        )

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            random_code = random.randint(1000, 9999)
            send_otp_code(
                phone_number=form.cleaned_data['phone'],
                code=random_code
            )
            OtpCode.objects.create(
                phone_number=form.cleaned_data['phone'],
                code=random_code
            )
            request.session['user-registration-info'] = {
                'full_name': form.cleaned_data['full_name'],
                'email': form.cleaned_data['email'],
                'phone_number': form.cleaned_data['phone'],
                'password': form.cleaned_data['password']
            }
            messages.success(request, 'We Sent You Code..!')
            return redirect('account_app:verify_code')
        return render(
            request,
            self.template_address,
            {'form': form}
        )



class UserRegistrationVerifyCodeView(View):
    form_class = VerifyCodeForm
    template_address = 'account/verify.html'

    def get(self, request):
        form = self.form_class()
        return render(
            request,
            self.template_address,
            {'form': form}
        )

    def post(self, request):
        user_session = request.session.get('user-registration-info')

        if not user_session:
            messages.error(request, 'Registration information not found')
            return redirect('account_app:register')

        code_inc = OtpCode.objects.filter(
            phone_number=user_session['phone_number']
        ).order_by('-id').first()

        if code_inc is None:
            messages.error(request, 'OTP code not found')
            return redirect('account_app:verify_code')

        form = self.form_class(request.POST)

        if form.is_valid():
            cd = form.cleaned_data

            if cd['code'] == code_inc.code:
                MyUser.objects.create_user(
                    user_session['full_name'],
                    user_session['email'],
                    user_session['phone_number'],
                    user_session['password']
                )
                code_inc.delete()
                del request.session['user-registration-info']
                messages.success(request, 'You Registered')
                return redirect('main_app:home')

            else:
                messages.error(request, 'This Code Is Wrong')
                return redirect('account_app:verify_code')

        return render(
            request,
            self.template_address,
            {'form': form}
        )

class UserLoginView(View):
    form_class = UserLoginForm
    template_address = 'account/user_login.html'

    def get(self, request):
        form = self.form_class()
        return render(
            request,
            self.template_address,
            {'form':form}
        )

    def post(self, request):
        form = self.form_class(request.POST)
        form.is_valid()
        cd = form.cleaned_data
        user = authenticate(
            phone_number=cd['phone'],
            password=cd['password'],
        )
        if user is not None:
            login(request, user)
            messages.success(request, 'Login Was SuccessFully..!')
            return redirect('main_app:home')
        return render(
            request,
            self.template_address,
            {'form': form}
        )

class UserLogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.success(request, 'Log Out Was SuccessFully..!')
        return redirect('main_app:home')

