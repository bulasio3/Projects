# Generated for the laboratory request and result workflow.
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0006_vitalsigns'),
    ]

    operations = [
        migrations.AddField(
            model_name='labtest',
            name='priority',
            field=models.CharField(choices=[('routine', 'Routine'), ('urgent', 'Urgent'), ('stat', 'STAT — Immediate')], default='routine', max_length=12),
        ),
        migrations.AddField(
            model_name='labtest',
            name='specimen',
            field=models.CharField(blank=True, max_length=120),
        ),
        migrations.AddField(
            model_name='labtest',
            name='result_notes',
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name='labtest',
            name='collected_by',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='lab_samples_collected', to='core.user'),
        ),
        migrations.AddField(
            model_name='labtest',
            name='collected_at',
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='labtest',
            name='result_entered_by',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='lab_results_entered', to='core.user'),
        ),
        migrations.AlterField(
            model_name='labtest',
            name='status',
            field=models.CharField(choices=[('pending', 'Awaiting sample'), ('sample', 'Sample collected'), ('processing', 'Processing'), ('ready', 'Result ready'), ('cancelled', 'Cancelled')], default='pending', max_length=20),
        ),
        migrations.AlterModelOptions(
            name='labtest',
            options={'ordering': ['-created_at']},
        ),
    ]
