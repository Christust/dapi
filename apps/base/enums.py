from django.db import models

class Status(models.TextChoices):
    INACTIVE = "inactive", "INACTIVO"
    ACTIVE = "active", "ACTIVO"

class CatalogType(models.TextChoices):
    PROSPECT_STATUS = "prospect_status", "Estatus del Prospecto"

class CRUD_Action(models.TextChoices):
    CREATE = "create", "Crear"
    UPDATE = "update", "Actualizar"
    DELETE = "delete", "Eliminar"

class UserType(models.TextChoices):
    SUPERADMIN = "superadmin", "Super Admin"
    RECRUITER = "recruiter", "Reclutador"