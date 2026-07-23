from django.shortcuts import render
from django.conf import settings
from django.core.mail import EmailMessage
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_POST
from .forms import ContactForm

RECEIVING_EMAIL = "arathisb574@gmail.com"

# Home page
def index(request):
    return render(request, "index.html")

# Resume page
def resume(request):
    return render(request, "resume.html")

# Contact page (GET request)
def contact(request):
    return render(request, "contact.html")

# Contact form submission (POST request)
@require_POST
@csrf_protect
def contact_submit(request):
    form = ContactForm(request.POST)

    if not form.is_valid():
        return JsonResponse({"success": False, "errors": form.errors}, status=400)

    contact = form.save()

    subject_line = f"Portfolio Contact: {contact.subject}"
    body = (
        f"You received a new message from your portfolio website.\n\n"
        f"Name: {contact.first_name} {contact.last_name}\n"
        f"Email: {contact.email}\n"
        f"Subject: {contact.subject}\n\n"
        f"Message:\n{contact.message}"
    )

    try:
        email = EmailMessage(
            subject=subject_line,
            body=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[RECEIVING_EMAIL],
            reply_to=[contact.email],
        )
        email.send(fail_silently=False)
    except Exception:
        pass

    return JsonResponse({
        "success": True,
        "message": "Thanks! I'll get back to you soon."
    })