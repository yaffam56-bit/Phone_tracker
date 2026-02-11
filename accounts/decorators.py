from django.shortcuts import redirect

def role_required(role):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if "role" not in request.session:
                return redirect("login")
            if request.session["role"] != role:
                return redirect("login")
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
from django.contrib.auth.decorators import user_passes_test

def admin_required(view_func):
    return user_passes_test(lambda u: u.is_authenticated and u.groups.filter(name="Admin").exists())(view_func)

def police_required(view_func):
    return user_passes_test(lambda u: u.is_authenticated and u.groups.filter(name="Police").exists())(view_func)

def employe_required(view_func):
    return user_passes_test(lambda u: u.is_authenticated and u.groups.filter(name="Employe").exists())(view_func)
def is_admin(user):
    return user.is_authenticated and user.groups.filter(name="Admin").exists()

def is_employee(user):
    return user.is_authenticated and user.groups.filter(name="Employe").exists()

def is_police(user):
    return user.is_authenticated and user.groups.filter(name="Police").exists()
