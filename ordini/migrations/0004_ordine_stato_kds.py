from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ordini', '0003_rigaordineextra'),
    ]

    operations = [
        migrations.AddField(
            model_name='ordine',
            name='stato_kds',
            field=models.CharField(
                choices=[
                    ('attesa', 'In attesa'),
                    ('in_preparazione', 'In preparazione'),
                    ('pronto', 'Pronto'),
                ],
                default='attesa',
                max_length=20,
            ),
        ),
    ]
