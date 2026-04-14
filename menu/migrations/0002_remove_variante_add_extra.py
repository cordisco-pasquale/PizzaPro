from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    """Step 2: elimina VarianteProdotto, crea ExtraIngrediente."""

    dependencies = [
        ('menu', '0001_initial'),
        ('ordini', '0002_remove_variante'),  # assicura che il FK sia già rimosso
        ('magazzino', '0001_initial'),
    ]

    operations = [
        migrations.DeleteModel(
            name='VarianteProdotto',
        ),
        migrations.CreateModel(
            name='ExtraIngrediente',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('prezzo_extra', models.DecimalField(decimal_places=2, default=0, max_digits=6)),
                ('attivo', models.BooleanField(default=True)),
                ('ingrediente', models.OneToOneField(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='extra_menu',
                    to='magazzino.ingrediente',
                )),
            ],
            options={
                'verbose_name': 'Extra ingrediente',
                'verbose_name_plural': 'Extra ingredienti',
                'ordering': ['ingrediente__nome'],
            },
        ),
    ]
