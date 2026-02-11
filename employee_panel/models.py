from django.core.mail import send_mail
from django.conf import settings

def save(self, *args, **kwargs):
    is_new = self.pk is None

    if not self.code_dossier:
        self.code_dossier = str(uuid.uuid4())[:8].upper()

    super().save(*args, **kwargs)

    if is_new:
        send_mail(
            subject="Votre déclaration de téléphone perdu",
            message=f"Votre code dossier est : {self.code_dossier}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[self.email],
            fail_silently=True,
        )
