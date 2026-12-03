from django.core.management.base import BaseCommand
from devices.models import Device


DEVICES = [
    ('NP-RTR-001', 'Chennai Core Router', 'Router', '10.10.1.1', 'Online', 'Chennai'),
    ('NP-RTR-002', 'Bengaluru Edge Router', 'Router', '10.10.2.1', 'Online', 'Bengaluru'),
    ('NP-RTR-003', 'Hyderabad Branch Router', 'Router', '10.10.3.1', 'Offline', 'Hyderabad'),
    ('NP-RTR-004', 'Coimbatore Access Router', 'Router', '10.10.4.1', 'Online', 'Coimbatore'),
    ('NP-RTR-005', 'Mumbai WAN Router', 'Router', '10.10.5.1', 'Online', 'Mumbai'),
    ('NP-SWT-001', 'Chennai Core Switch', 'Switch', '10.20.1.10', 'Online', 'Chennai'),
    ('NP-SWT-002', 'Bengaluru Floor Switch', 'Switch', '10.20.2.10', 'Online', 'Bengaluru'),
    ('NP-SWT-003', 'Hyderabad Distribution Switch', 'Switch', '10.20.3.10', 'Online', 'Hyderabad'),
    ('NP-SWT-004', 'Coimbatore Access Switch', 'Switch', '10.20.4.10', 'Offline', 'Coimbatore'),
    ('NP-SWT-005', 'Mumbai Edge Switch', 'Switch', '10.20.5.10', 'Online', 'Mumbai'),
    ('NP-SRV-001', 'Chennai Database Server', 'Server', '10.30.1.20', 'Online', 'Chennai'),
    ('NP-SRV-002', 'Bengaluru Application Server', 'Server', '10.30.2.20', 'Offline', 'Bengaluru'),
    ('NP-SRV-003', 'Hyderabad API Server', 'Server', '10.30.3.20', 'Online', 'Hyderabad'),
    ('NP-SRV-004', 'Coimbatore Monitoring Server', 'Server', '10.30.4.20', 'Offline', 'Coimbatore'),
    ('NP-SRV-005', 'Mumbai Backup Server', 'Server', '10.30.5.20', 'Online', 'Mumbai'),
]


class Command(BaseCommand):
    help = 'Seed 15 predefined NetPulse devices without overwriting existing records'

    def handle(self, *args, **options):
        created_count = 0
        existing_count = 0
        for device_id, name, device_type, ip_address, status, location in DEVICES:
            defaults = {
                'device_name': name,
                'device_type': device_type,
                'ip_address': ip_address,
                'status': status,
                'location': location,
            }
            _, created = Device.objects.get_or_create(device_id=device_id, defaults=defaults)
            created_count += int(created)
            existing_count += int(not created)

        total = Device.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f'Created: {created_count}; Existing: {existing_count}; Current total: {total}'
            )
        )
