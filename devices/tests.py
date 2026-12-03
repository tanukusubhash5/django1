from django.contrib.admin.sites import site
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from io import StringIO

from .models import Device


class DeviceModelAdminTests(TestCase):
    def setUp(self):
        self.device = Device.objects.create(
            device_id='NP-TST-001',
            device_name='Test Core Router',
            device_type='Router',
            ip_address='10.10.0.1',
            location='Chennai',
        )

    def test_defaults_uniqueness_str_and_admin_registration(self):
        self.assertEqual(self.device.status, 'Online')
        self.assertEqual(str(self.device), 'NP-TST-001 - Test Core Router')
        self.assertIn(Device, site._registry)
        with self.assertRaises(Exception):
            Device.objects.create(
                device_id='NP-TST-001',
                device_name='Duplicate',
                device_type='Switch',
                ip_address='10.10.0.2',
                location='Mumbai',
            )


class DashboardInventoryTests(TestCase):
    def setUp(self):
        for index, (status, location, device_type) in enumerate([
            ('Online', 'Chennai', 'Router'),
            ('Online', 'Bengaluru', 'Switch'),
            ('Offline', 'Chennai', 'Server'),
        ], start=1):
            Device.objects.create(
                device_id=f'NP-INV-{index}',
                device_name=f'Test Device {index}',
                device_type=device_type,
                ip_address=f'10.40.0.{index}',
                status=status,
                location=location,
            )

    def test_dashboard_counts(self):
        response = self.client.get(reverse('dashboard'))
        self.assertContains(response, '3')
        self.assertContains(response, '2')
        self.assertContains(response, '1')
        self.assertEqual(response.context['location_count'], 2)

    def test_inventory_search_and_filters(self):
        response = self.client.get(reverse('device_list'), {'search': 'Device 1'})
        self.assertContains(response, 'Test Device 1')
        self.assertEqual(response.context['devices'].count(), 1)

        response = self.client.get(reverse('device_list'), {'status': 'Offline', 'device_type': 'Server'})
        self.assertContains(response, 'Test Device 3')
        self.assertEqual(response.context['devices'].count(), 1)

    def test_empty_state_and_add_link(self):
        Device.objects.all().delete()
        response = self.client.get(reverse('device_list'))
        self.assertContains(response, 'No devices found.')
        self.assertContains(response, reverse('admin:devices_device_add'))


class SeedCommandTests(TestCase):
    def test_seed_is_idempotent_and_preserves_existing_records(self):
        existing = Device.objects.create(
            device_id='NP-CUSTOM-001',
            device_name='Learner Existing Device',
            device_type='Router',
            ip_address='10.99.0.1',
            status='Online',
            location='Pune',
        )
        first_output = StringIO()
        call_command('seed_devices', stdout=first_output)
        self.assertIn('Created: 15', first_output.getvalue())

        second_output = StringIO()
        call_command('seed_devices', stdout=second_output)
        self.assertIn('Created: 0', second_output.getvalue())
        self.assertEqual(Device.objects.count(), 16)
        self.assertTrue(Device.objects.filter(pk=existing.pk).exists())
