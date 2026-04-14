from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    """Step 3: crea RigaOrdineExtra (dipende da ExtraIngrediente già creato)."""

    dependencies = [
        ('ordini', '0002_remove_variante'),
        ('menu', '0002_remove_variante_add_extra'),
    ]

    operations = [
        migrations.CreateModel(
            name='RigaOrdineExtra',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('prezzo_al_momento', models.DecimalField(decimal_places=2, max_digits=6)),
                ('extra', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to='menu.extraingrediente',
                )),
                ('riga', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='extras',
                    to='ordini.rigaordine',
                )),
            ],
            options={
                'verbose_name': 'Extra riga ordine',
                'verbose_name_plural': 'Extra righe ordine',
            },
        ),
    ]
