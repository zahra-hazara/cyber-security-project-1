from django.shortcuts import render, redirect
from django.db import connection
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required

# --- HOME PAGE ---
def home(request):
    return render(request, 'base.html')

# --- FLAW 1: SQL INJECTION ---
def sql_injection(request):
    # Get the search term from the URL (e.g., ?q=admin)
    query = request.GET.get('q')
    users = []

    if query:
        # VULNERABLE CODE (Now Commented Out):
        # We allow the user to inject SQL directly into the command string.
        # Try inputting: ' OR '1'='1
        # with connection.cursor() as cursor:
        #     cursor.execute(f"SELECT username FROM auth_user WHERE username = '{query}'")
        #     users = cursor.fetchall()
            
        # FIX (Now Active):
        with connection.cursor() as cursor:
            # Use parameters (%s) so the database treats input as data, not code.
            cursor.execute("SELECT username FROM auth_user WHERE username = %s", [query])
            users = cursor.fetchall()
    
    return render(request, 'sql_injection.html', {'users': users})

# --- FLAW 2: CROSS-SITE SCRIPTING (XSS) ---
def xss(request):
    # Get the message from the URL
    message = request.GET.get('message', '')

    # The vulnerability here is actually in the TEMPLATE (xss.html).
    # We are rendering this variable using the |safe filter there.
    
    # FIX (Commented Out):
    # The fix is to remove the |safe filter in the template.
    # Django auto-escapes all variables by default.

    return render(request, 'xss.html', {'message': message})


# --- FLAW 3: BROKEN ACCESS CONTROL (IDOR) ---
def idor(request, user_id):
    # FLAW: We trust the user_id from the URL without checking permissions.
    # A user can change /idor/1/ to /idor/2/ to see someone else's data.
    
    try:
        # VULNERABLE CODE:
        target_user = User.objects.get(id=user_id)
        
        # FIX (Commented Out):
        # # Check if the logged-in user matches the requested ID
        if request.user.id != user_id and not request.user.is_superuser:
            return HttpResponse("Unauthorized: You cannot view this profile.", status=403)
        target_user = User.objects.get(id=user_id)

    except User.DoesNotExist:
        return HttpResponse("User not found", status=404)

    return render(request, 'idor.html', {'target_user': target_user})


# --- FLAW 4: CROSS-SITE REQUEST FORGERY (CSRF) ---
#@csrf_exempt  # <--- THIS DECORATOR DISABLES DJANGO'S PROTECTION
def csrf(request):
    new_email = None
    
    if request.method == 'POST':
        # VULNERABLE CODE:
        # This view accepts POST requests from ANY source (even other websites)
        # because of @csrf_exempt and missing {% csrf_token %} in the template.
        new_email = request.POST.get('email')
        
        # In a real app, we would save this to the DB here:
        # request.user.email = new_email
        # request.user.save()

    # FIX (Commented Out):
    # 1. Remove the @csrf_exempt decorator above.
    # 2. Add {% csrf_token %} inside the <form> in csrf.html.

    return render(request, 'csrf.html', {'new_email': new_email})


# --- FLAW 5: SECURITY MISCONFIGURATION (SENSITIVE DATA EXPOSURE) ---
@csrf_exempt
def logging_flaw(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # VULNERABLE CODE:
        # Developers sometimes leave debug prints in production.
        # This writes the plaintext password to the server console/logs.
        #print(f"DEBUG LOG - Login Attempt: {username} / {password}")

        # FIX (Commented Out):
        # Never log sensitive data like passwords!
        print(f"DEBUG LOG - Login Attempt: {username} / *****")

    return render(request, 'logging.html')