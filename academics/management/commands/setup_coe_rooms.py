"""Load the College of Engineering room assignment (priority rooms per program) given by the office.

    python manage.py setup_coe_rooms          # apply
    python manage.py setup_coe_rooms --dry-run

Safe to run again: it only adds what is missing and sets each program's priority rooms to exactly this list.
After this, change assignments in the app: Programs & Accounts -> Edit (program) -> Priority rooms.
"""
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from academics import catalog
from academics.models import Building, College, Program, Room

PRIORITY = {          # program code -> EB rooms it gets first
    'BSEE': ['401', '402'],
    'BSECE': ['403', '404'],
    'BSCPE': ['405', '408', '409'],
    'BSCE': ['406', '407', '410', '411', '412'],
}
SHARED_LABS = ['204', '205', '206', '207', '208', '209', '210']   # 2nd-floor computer labs, shared by all COE programs


class Command(BaseCommand):
    help = 'Create missing COE programs/rooms and set the COE priority rooms (EB 401–412, labs EB 204–210).'

    def add_arguments(self, parser):
        parser.add_argument('--dry-run', action='store_true', help='Show what would change, then undo it.')

    def handle(self, *args, dry_run=False, **opts):
        coe = College.objects.filter(code='COE').first()
        if not coe:
            raise CommandError('College COE does not exist.')
        log = []
        eb = Building.objects.filter(code='EB').first()
        if not eb and not dry_run:  # fresh installation
            eb = Building.objects.create(code='EB', name='Engineering Building', college=coe)
            log.append('+ building EB (Engineering Building)')
        if not eb:
            raise CommandError('Building EB does not exist (run without --dry-run to create it).')
        with transaction.atomic():
            programs = {}
            for code in PRIORITY:
                p = Program.objects.filter(code__iexact=code).first()
                if not p:
                    entry = catalog.find(code) or {'name': code, 'prefix': ''}
                    p = Program.objects.create(college=coe, code=code, name=entry['name'], section_prefix=entry['prefix'])
                    log.append(f'+ program {code} ({p.name})')
                programs[code] = p

            def room(num, lab):
                code = f'EB {num}'
                r = Room.objects.filter(code__iexact=code).first()
                if not r:
                    r = Room.objects.create(code=code, building=eb, room_type=Room.LAB if lab else Room.LECTURE)
                    log.append(f'+ room {code} ({"laboratory" if lab else "lecture"})')
                elif r.building_id != eb.pk:
                    r.building = eb
                    r.save(update_fields=['building'])
                return r

            listed = set()
            for code, nums in PRIORITY.items():
                p = programs[code]
                for n in nums:
                    r = room(n, lab=False)
                    listed.add(r.pk)
                    changed = []
                    if r.is_lab:                  # program rooms are lecture rooms; labs are EB 204-210
                        log.append(f'~ {r.code}: laboratory -> lecture')
                        r.room_type = Room.LECTURE
                        changed.append('room_type')
                    if r.in_charge_id != p.pk:
                        log.append(f'~ {r.code}: priority {r.in_charge.code if r.in_charge_id else "none"} -> {code}')
                        r.in_charge = p
                        changed.append('in_charge')
                    if changed:
                        r.save(update_fields=changed)
            for n in SHARED_LABS:
                r = room(n, lab=True)
                listed.add(r.pk)
                changed = []
                if not r.is_lab:
                    r.room_type = Room.LAB
                    changed.append('room_type')
                if r.in_charge_id:
                    log.append(f'~ {r.code}: priority {r.in_charge.code} -> shared by all COE')
                    r.in_charge = None
                    changed.append('in_charge')
                if changed:
                    r.save(update_fields=changed)
            # Each listed program's priority rooms are exactly the list above.
            for r in Room.objects.filter(in_charge__in=programs.values()).exclude(pk__in=listed):
                log.append(f'~ {r.code}: priority {r.in_charge.code} -> shared (not in the COE list)')
                r.in_charge = None
                r.save(update_fields=['in_charge'])
            for line in log or ['Nothing to change; already up to date.']:
                self.stdout.write(line)
            if dry_run:
                transaction.set_rollback(True)
                self.stdout.write(self.style.WARNING('Dry run: nothing saved.'))
            else:
                self.stdout.write(self.style.SUCCESS(f'Done: {len(log)} change(s).'))
