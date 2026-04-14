from django.db import migrations


class Migration(migrations.Migration):
    """Step 1: rimuovi il FK variante da RigaOrdine (prima che VarianteProdotto venga eliminato)."""

    dependencies = [
        ('ordini', '0001_initial'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='rigaordine',
            name='variante',
        ),
    ]
