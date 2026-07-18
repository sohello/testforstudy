from django.shortcuts import render, redirect, reverse
from django.http import JsonResponse
import string
import random
from django.core.mail import send_mail
from .models import CaptchaModel
from django.views.decorators.http import require_http_methods
from .forms import RegisterForm, LoginForm
from django.contrib.auth import get_user_model, login, logout
from django.views.decorators.csrf import csrf_protect

User = get_user_model()

# Create your views here.
@require_http_methods(['GET', 'POST'])
@csrf_protect
def bklogin(request):
    if request.method == 'GET':
        return render(request, 'login.html')
    else:
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            remember = form.cleaned_data.get('remember')
            user = User.objects.filter(email=email).first()
            if user and user.check_password(password):
                login(request, user)
                if not remember:
                    request.session.set_expiry(0)
                return redirect(reverse('blog:index'))
            else:
                form.add_error(None, '邮箱或密码错误')
                return render(request, 'login.html', {'form': form})
        else:
            return render(request, 'login.html', {'form': form})

def bklogout(request):
    logout(request)
    return redirect(reverse('blog:index'))


@require_http_methods(['GET', 'POST'])
@csrf_protect
def bkregister(request):
    if request.method == 'GET':
        return render(request, 'register.html')
    else:
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            User.objects.create_user(username=username, email=email, password=password)
            return redirect(reverse('bkuser:login'))
        else:
            return render(request, 'register.html', {'form': form})

def send_email_captcha(request):
    email = request.GET.get('email')
    if not email:
       return JsonResponse({'code': 400, 'msg': '请输入邮箱'})
    captcha = ''.join(random.choices(string.ascii_letters + string.digits, k=4))
    send_email = send_mail('注册验证码', f'您的验证码是：{captcha}', from_email=None, recipient_list=[email])
    CaptchaModel.objects.update_or_create(email=email, defaults={'captcha': captcha})

    if send_email:
        return JsonResponse({'code': 200, 'msg': '发送成功', 'captcha': captcha})
    else:
        return JsonResponse({'code': 400, 'msg': '发送失败'})
