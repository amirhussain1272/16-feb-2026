from django.contrib import admin
from account.models import CustomUser,Organization,Practice,Patient,Procedure,Claim,Payment

admin.site.register(Practice)
admin.site.register(Patient)
admin.site.register(Procedure)
admin.site.register(Claim)
admin.site.register(Payment)
admin.site.register(Organization)
admin.site.register(CustomUser)

# Register your models here.
