from django.db.models import Q
from django.shortcuts import render
from django.urls import reverse
from .models import Device

def dashboard(request):
    devices = Device.objects.all()
    context = {
        'total_devices': devices.count(),
        'online_devices': devices.filter(status=Device.Status.ONLINE).count(),
        'offline_devices': devices.filter(status=Device.Status.OFFLINE).count(),
        'location_count': devices.values('location').distinct().count(),
        'router_count': devices.filter(device_type=Device.DeviceType.ROUTER).count(),
        'switch_count': devices.filter(device_type=Device.DeviceType.SWITCH).count(),
        'server_count': devices.filter(device_type=Device.DeviceType.SERVER).count(),
        'recent_devices': devices.order_by('-created_at')[:5],
        'add_device_url': reverse('admin:devices_device_add'),
    }
    return render(request, 'devices/dashboard.html', context)

def device_list(request):
    search = request.GET.get('search', '').strip()
    device_type = request.GET.get('device_type', '').strip()
    status = request.GET.get('status', '').strip()

    devices = Device.objects.all()
    if search:
        devices = devices.filter(
            Q(device_name__icontains=search)
            | Q(device_id__icontains=search)
            | Q(ip_address__icontains=search)
            | Q(location__icontains=search)
        )
    if device_type:
        devices = devices.filter(device_type=device_type)
    if status:
        devices = devices.filter(status=status)

    context = {
        'devices': devices,
        'search': search,
        'device_type': device_type,
        'status': status,
        'device_types': Device.DeviceType.choices,
        'statuses': Device.Status.choices,
        'add_device_url': reverse('admin:devices_device_add'),
    }
    return render(request, 'devices/device_list.html', context)
