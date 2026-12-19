from django.db import models
class Transaction(models.Model):
    TYPE_CHOICES=[("RECETTE","Recette"),("DEPENSE","Dépense"),]
    type = models.CharField(max_length=10,choices=TYPE_CHOICES)
    description = models.CharField(max_length=200)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)
    def __str__(self):
        return f"{self.type}-{self.description}"

# Create your models here.
