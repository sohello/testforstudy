from django import forms
from django.contrib.auth import get_user_model
User = get_user_model()
from .models import CaptchaModel
class RegisterForm(forms.Form):
    username = forms.CharField(max_length=20, min_length=2, error_messages={
        'required': '请输入用户名',
        'min_length': '用户名长度不能小于2位',
        'max_length': '用户名长度不能超过20位',
    })
    email = forms.EmailField(error_messages={
        'required': '请输入邮箱',
        'invalid': '请输入正确的邮箱格式',
    })
    password = forms.CharField(min_length=6, max_length=20, error_messages={
        'required': '请输入密码',
        'min_length': '密码长度不能小于6位',
        'max_length': '密码长度不能超过20位',
    })
    captcha = forms.CharField(min_length=4, max_length=4, error_messages={
        'required': '请输入正确的验证码',
    })


    def clean_email(self):
        email = self.cleaned_data.get('email')
        exists = User.objects.filter(email=email).exists()
        if exists:
            raise forms.ValidationError('邮箱已注册')
        return email

    def clean_captcha(self):
        # 检查邮箱是否已通过验证
        if 'email' not in self.cleaned_data:
            # 邮箱验证失败，跳过验证码验证
            return self.cleaned_data.get('captcha')

        captcha = self.cleaned_data.get('captcha')
        email = self.cleaned_data.get('email')
        captcha_model = CaptchaModel.objects.filter(email=email, captcha=captcha).first()
        if not captcha_model:
            raise forms.ValidationError('验证码错误')
        captcha_model.delete()
        return captcha


class LoginForm(forms.Form):
    email = forms.EmailField(error_messages={
        'required': '请输入正确的邮箱',
    })
    password = forms.CharField(min_length=6, max_length=20, error_messages={
        'required': '请输入正确的密码',
    })
    remember = forms.IntegerField(required=False)
