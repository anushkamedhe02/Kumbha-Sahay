from django.db import migrations


def create_sample_accommodations(apps, schema_editor):
    Accommodation = apps.get_model('accommodation', 'Accommodation')
    if Accommodation.objects.exists():
        return

    Accommodation.objects.create(
        name='Riverfront Hotel Nashik',
        type='hotel',
        address='123 Ramkund Road, Nashik',
        capacity=50,
        available=20,
        price_per_night=2500.00,
    )
    Accommodation.objects.create(
        name='Sula View Inn',
        type='hotel',
        address='Near Sula Vineyards, Nashik',
        capacity=40,
        available=15,
        price_per_night=1800.00,
    )
    Accommodation.objects.create(
        name='Pandavleni Tents',
        type='tent',
        address='Pandavleni Caves vicinity',
        capacity=100,
        available=60,
        price_per_night=500.00,
    )
    Accommodation.objects.create(
        name='Shree Dharamshala',
        type='dharamshala',
        address='Near Ramkund, Nashik',
        capacity=80,
        available=50,
        price_per_night=0.00,
    )


class Migration(migrations.Migration):

    dependencies = [
        ('accommodation', '0002_booking'),
    ]

    operations = [
        migrations.RunPython(create_sample_accommodations),
    ]
