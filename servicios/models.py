from django.db import models
from django.contrib.auth.models import User

class Servicio(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    empresa = models.CharField(max_length=150, blank=True, null=True)
    rut = models.CharField(max_length=20, blank=True, null=True)
    correo = models.EmailField(blank=True, null=True)
    telefono = models.CharField(max_length=30, blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} ({self.empresa})" if self.empresa else self.nombre

class Proyecto(models.Model):
    ESTADOS = [
        ('en_curso', 'En Curso'),
        ('pausado', 'Pausado'),
        ('entregado', 'Entregado'),
    ]

    nombre = models.CharField(max_length=200)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, null=True, blank=True)
    servicio = models.ForeignKey(Servicio, on_delete=models.SET_NULL, null=True, blank=True) # <--- Relación con el servicio
    requerimientos = models.TextField(blank=True, null=True)
    presupuesto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='en_curso')
    responsable = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    fecha_inicio = models.DateField(null=True, blank=True)
    fecha_termino = models.DateField(null=True, blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Tarea(models.Model):
    ESTADOS = [
        ('todo', 'Por Hacer'),
        ('desarrollo', 'En Desarrollo'),
        ('revision', 'En Revisión'),
        ('pausado', 'En pausa'),
        ('finalizado', 'Finalizado'),
    ]
    
    PRIORIDADES = [
        ('high', 'Alta'),
        ('medium', 'Media'),
        ('low', 'Baja'),
    ]

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=50, default='General')
    estado = models.CharField(max_length=20, choices=ESTADOS, default='todo')
    prioridad = models.CharField(max_length=10, choices=PRIORIDADES, default='medium')
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, null=True, blank=True) # <--- Relación directa con el Proyecto
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class TransaccionFinanciera(models.Model):
    TIPO_CHOICES = [
        ('ingreso', 'Ingreso por Venta'),
        ('egreso_operativo', 'Gasto Operativo (OpEx)'),
        ('egreso_personal', 'Remuneraciones / Freelancers'),
        ('impuesto', 'Impuestos (IVA / PPM)'),
    ]
    
    ESTADO_PAGO = [
        ('pagado', 'Pagado / Recibido'),
        ('pendiente', 'Pendiente de Cobro/Pago'),
    ]

    concepto = models.CharField(max_length=200)
    tipo = models.CharField(max_length=25, choices=TIPO_CHOICES, default='ingreso')
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    categoria = models.CharField(max_length=100)
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True)
    proyecto = models.ForeignKey(Proyecto, on_delete=models.SET_NULL, null=True, blank=True)
    estado = models.CharField(max_length=15, choices=ESTADO_PAGO, default='pagado')
    fecha = models.DateField()
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.concepto} - ${self.monto:,.0f} CLP"


class DocumentoCorporativo(models.Model):
    TIPO_DOCUMENTO = [
        ('cotizacion', 'Cotización Comercial'),
        ('contrato', 'Contrato de Servicios'),
        ('propuesta', 'Presentación / Propuesta (PPT)'),
        ('otro', 'Otro Documento'),
    ]

    titulo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=30, choices=TIPO_DOCUMENTO, default='cotizacion')
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True)
    proyecto = models.ForeignKey(Proyecto, on_delete=models.SET_NULL, null=True, blank=True)
    contenido = models.TextField(help_text="Detalle, términos o texto clave del documento con la marca Korenai.")
    archivo_adjunto = models.FileField(upload_to='documentos/', blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.get_tipo_display()}] {self.titulo}"

class MiembroEquipo(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nombre = models.CharField(max_length=150)
    telefono = models.CharField(max_length=30, blank=True, null=True)
    profesion = models.CharField(max_length=100, blank=True, null=True) # <--- Agregado
    correo = models.EmailField(blank=True, null=True)
    imagen = models.ImageField(upload_to='equipo/', blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre