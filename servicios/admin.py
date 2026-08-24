from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import Servicio, Cliente, Tarea, Proyecto, TransaccionFinanciera, DocumentoCorporativo, MiembroEquipo

# Opcional: Si quieres que el perfil del equipo aparezca integrado dentro del usuario en el admin
class MiembroEquipoInline(admin.StackedInline):
    model = MiembroEquipo
    can_delete = False
    verbose_name_plural = 'Perfil de Equipo'

class CustomUserAdmin(UserAdmin):
    inlines = (MiembroEquipoInline,)

# Re-registramos User para que incluya el perfil de equipo
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Registro de tus otros modelos
admin.site.register(Servicio)
admin.site.register(Cliente)
admin.site.register(Tarea)
admin.site.register(Proyecto)
admin.site.register(TransaccionFinanciera)
admin.site.register(DocumentoCorporativo)
admin.site.register(MiembroEquipo)