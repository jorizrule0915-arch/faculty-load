from pathlib import Path

from django.conf import settings

from academics.models import Term

from . import services
from .models import ProgramSchedule


def app_context(request):
    user = getattr(request, 'user', None)
    if not user or not user.is_authenticated:
        return {}
    term = getattr(request, 'term', None) or services.current_term(request)
    program = getattr(request, 'program', None) or services.current_program(request)
    status = ProgramSchedule.objects.filter(program=program, term=term).first() if program and term else None
    return {
        'all_terms': Term.objects.all(),
        'my_programs': services.viewable_programs(user),
        'cur_term': term,
        'cur_program': program,
        'cur_status': status,
        'can_edit': getattr(request, 'can_edit', False),
        'can_manage': getattr(request, 'can_manage', False),
        'incoming_requests': services.pending_request_count(user, term),
    }


def static_version(request):
    """?v=<last change of app.css/tour.js>, so browsers fetch fresh CSS/JS after an update (dev has no hashed names)."""
    newest = 0
    for rel in ('css/app.css', 'js/tour.js'):
        for root in settings.STATICFILES_DIRS:
            try:
                newest = max(newest, int((Path(root) / rel).stat().st_mtime))
            except OSError:
                pass
    return {'static_v': newest}
