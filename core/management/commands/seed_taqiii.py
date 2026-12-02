from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from accounts.models import Role, User
from companies.models import BusCompany
from core.models import SystemSetting
from drivers.models import Driver
from fleet.models import Bus, MaintenanceRecord
from routes.models import Route, RouteStop
from scheduling.models import Trip
from terminals.models import Terminal


class Command(BaseCommand):
    help = 'Seeds TAQIII MOVERS with enterprise demo data and default admin user'

    def handle(self, *args, **options):
        SystemSetting.objects.get_or_create(pk=1)

        roles_spec = [
            ('SUPER_ADMIN', 'Full unrestricted system control', True, True, True, True, True, True),
            ('ADMIN', 'Administrative operational control', True, True, True, True, True, True),
            ('OPS_MANAGER', 'Manages fleet, routes, drivers, and trips', False, True, True, True, False, True),
            ('DISPATCHER', 'Schedules and monitors daily trips', False, False, False, True, False, True),
            ('VIEWER', 'Read-only analytics and report access', False, False, False, False, False, True),
        ]
        role_map = {}
        for r_name, desc, u, f, rt, sc, dl, ex in roles_spec:
            role_obj, _ = Role.objects.get_or_create(
                name=r_name,
                defaults={
                    'description': desc,
                    'can_manage_users': u, 'can_manage_fleet': f,
                    'can_manage_routes': rt, 'can_schedule_trips': sc,
                    'can_delete_records': dl, 'can_export_reports': ex,
                }
            )
            role_map[r_name] = role_obj

        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_superuser(
                username='admin',
                email='admin@taqiiimovers.pk',
                password='Taqiii@2026',
                first_name='Rana Taqweem',
                last_name='Bari',
                role=role_map['SUPER_ADMIN'],
                phone='+92-300-1112233',
            )
            self.stdout.write(self.style.SUCCESS(f"Created default superuser: {admin_user.username} / Taqiii@2026"))

        company_main, _ = BusCompany.objects.get_or_create(
            registration_number='SECP-PK-88412',
            defaults={
                'name': 'TAQIII MOVERS Executive Coach Lines',
                'contact_number': '+92-42-111-827-444',
                'email': 'operations@taqiiimovers.pk',
                'address': 'Main Boulevard Gulberg III, Lahore, Pakistan',
                'status': 'ACTIVE',
            }
        )
        company_partner, _ = BusCompany.objects.get_or_create(
            registration_number='SECP-PK-99204',
            defaults={
                'name': 'TAQIII Royal Gold Express',
                'contact_number': '+92-51-111-827-555',
                'email': 'islamabad@taqiiimovers.pk',
                'address': 'Blue Area, Jinnah Avenue, Islamabad, Pakistan',
                'status': 'ACTIVE',
            }
        )

        terminals_data = [
            ('Thokar Niaz Baig Executive Terminal', 'Lahore', 'Multan Road, Thokar Niaz Baig, Lahore', '+92-42-35960011', 'Kamran Siddiqui'),
            ('Faizabad Interchange Hub', 'Islamabad', 'Murree Road, Faizabad, Islamabad', '+92-51-4851122', 'Tariq Mahmood'),
            ('Farid Gate Central Terminal', 'Bahawalpur', 'Circular Road, Near Farid Gate, Bahawalpur', '+92-62-2884410', 'Usman Ghani'),
            ('Vehari Chowk Terminal', 'Multan', 'Main Vehari Chowk, Multan', '+92-61-6529900', 'Bilal Ahmed'),
            ('Haji Camp Executive Stand', 'Peshawar', 'GT Road, Haji Camp, Peshawar', '+92-91-2260455', 'Fawad Khan'),
            ('Sohrab Goth Luxury Terminal', 'Karachi', 'Super Highway, Sohrab Goth, Karachi', '+92-21-36341199', 'Salman Raza'),
        ]
        term_map = {}
        for name, city, addr, phone, mgr in terminals_data:
            t, _ = Terminal.objects.get_or_create(
                name=name, city=city,
                defaults={'address': addr, 'contact_number': phone, 'manager_name': mgr}
            )
            term_map[city] = t

        buses_data = [
            (company_main, 'LEA-26-9001', 'TQM-101', 'Yutong ZK6122H9 Master', 'Yutong', 'BUSINESS', 36, '2x1', 2025, 'ACTIVE'),
            (company_main, 'LEA-26-9002', 'TQM-102', 'Daewoo BH117H Cruiser', 'Daewoo', 'EXECUTIVE', 40, '2x2', 2024, 'ACTIVE'),
            (company_partner, 'ICT-26-4410', 'TQM-103', 'Higer KLQ6129Q Luxury', 'Higer', 'LUXURY', 36, '2x1', 2026, 'ACTIVE'),
            (company_main, 'BWP-25-7721', 'TQM-104', 'Mercedes-Benz Tourismo', 'Mercedes-Benz', 'SLEEPER', 30, '2x1', 2025, 'ACTIVE'),
            (company_partner, 'LHR-24-5519', 'TQM-105', 'King Long XMQ6127', 'King Long', 'STANDARD', 44, '2x2', 2023, 'MAINTENANCE'),
        ]
        bus_objs = []
        for comp, reg, flt, mdl, mfg, btype, cap, cfg, yr, st in buses_data:
            b, _ = Bus.objects.get_or_create(
                registration_number=reg,
                defaults={
                    'company': comp, 'fleet_number': flt, 'model_name': mdl,
                    'manufacturer': mfg, 'bus_type': btype, 'seating_capacity': cap,
                    'seat_layout_config': cfg, 'manufacturing_year': yr, 'status': st,
                    'additional_facilities': '5G Wi-Fi, USB-C Fast Ports, Individual VOD Screens, Refreshments'
                }
            )
            bus_objs.append(b)

        MaintenanceRecord.objects.get_or_create(
            bus=bus_objs[4],
            service_date=timezone.localdate(),
            defaults={
                'description': 'Scheduled turbocharger inspection and brake pad replacement',
                'cost': 85000.00,
                'workshop_name': 'TAQIII Central Engineering Workshop Lahore',
                'resolved': False,
            }
        )

        drivers_data = [
            ('Muhammad Arshad', '35202-4419283-1', 'LHR-HTV-88210', 12, 'ACTIVE'),
            ('Zafar Iqbal', '31202-7738192-5', 'BWP-HTV-55109', 9, 'ACTIVE'),
            ('Sajjad Hussain', '61101-9920183-3', 'ICT-HTV-30192', 15, 'ACTIVE'),
            ('Nadeem Abbas', '36302-1192837-7', 'MUX-HTV-64812', 7, 'ACTIVE'),
            ('Tariq Javed', '35201-8841209-9', 'LHR-HTV-19044', 11, 'INACTIVE'),
        ]
        driver_objs = []
        for name, cnic, lic, exp, st in drivers_data:
            d, _ = Driver.objects.get_or_create(
                cnic_number=cnic,
                defaults={
                    'full_name': name, 'license_number': lic,
                    'license_expiry_date': timezone.localdate() + timedelta(days=730),
                    'contact_number': '+92-300-8451200', 'emergency_contact': '+92-321-4009811',
                    'address': 'Punjab, Pakistan', 'experience_years': exp, 'status': st
                }
            )
            driver_objs.append(d)

        r1, _ = Route.objects.get_or_create(
            name='Lahore to Islamabad Express (M-2)',
            defaults={
                'starting_city': 'Lahore', 'starting_terminal': term_map['Lahore'],
                'destination_city': 'Islamabad', 'destination_terminal': term_map['Islamabad'],
                'total_distance_km': 375, 'estimated_duration_minutes': 270,
                'description': 'Non-stop M-2 Motorway Gold Class service.',
            }
        )
        r2, _ = Route.objects.get_or_create(
            name='Lahore to Bahawalpur Executive',
            defaults={
                'starting_city': 'Lahore', 'starting_terminal': term_map['Lahore'],
                'destination_city': 'Bahawalpur', 'destination_terminal': term_map['Bahawalpur'],
                'total_distance_km': 420, 'estimated_duration_minutes': 330,
                'description': 'Via M-3 Motorway & Multan Vehari Chowk interchange.',
            }
        )
        RouteStop.objects.get_or_create(route=r2, sequence=1, defaults={
            'terminal': term_map['Multan'], 'offset_arrival_minutes': 210, 'stop_duration_minutes': 20
        })

        r3, _ = Route.objects.get_or_create(
            name='Islamabad to Peshawar M-1 Shuttle',
            defaults={
                'starting_city': 'Islamabad', 'starting_terminal': term_map['Islamabad'],
                'destination_city': 'Peshawar', 'destination_terminal': term_map['Peshawar'],
                'total_distance_km': 185, 'estimated_duration_minutes': 150,
            }
        )

        now = timezone.now().replace(minute=0, second=0, microsecond=0)
        if not Trip.objects.exists():
            Trip.objects.create(
                bus=bus_objs[0], driver=driver_objs[0], route=r1,
                departure_datetime=now + timedelta(hours=2),
                estimated_arrival_datetime=now + timedelta(hours=6, minutes=30),
                status='SCHEDULED'
            )
            Trip.objects.create(
                bus=bus_objs[1], driver=driver_objs[1], route=r2,
                departure_datetime=now + timedelta(hours=4),
                estimated_arrival_datetime=now + timedelta(hours=9, minutes=30),
                status='BOARDING'
            )
            Trip.objects.create(
                bus=bus_objs[2], driver=driver_objs[2], route=r3,
                departure_datetime=now - timedelta(hours=5),
                estimated_arrival_datetime=now - timedelta(hours=2, minutes=30),
                status='COMPLETED'
            )

        self.stdout.write(self.style.SUCCESS('TAQIII MOVERS enterprise demo data seeded successfully!'))
