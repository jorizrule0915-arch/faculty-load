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
    }
