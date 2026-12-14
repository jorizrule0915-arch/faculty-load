"""Faculty per college and program, typed from the office organizational charts (AY 2025-2026).

Loaded with:  python manage.py load_faculty_roster [--dry-run] [--college CTE]

Edit freely: fix a spelling, move a person to another program, add or remove a line, then run the command
again. It never deletes anyone; it adds who is missing and updates who is already there (matched by surname
inside the same college).

Each line: (printed name, academic rank, 'GL' if guest lecturer). The program chair is listed first.
Names marked  # check  were hard to read on the photo.
"""

# Programs that are not in academics/catalog.py (or must sit under a different college than the catalog says).
EXTRA_PROGRAMS = {
    # code: (college, full name, section prefix)
    # BET programs (CMO 20 s. 2025) — formerly BEET, BEXET, BAET and BMET.
    'BET-EET': ('COE', 'Bachelor of Engineering Technology major in Electrical Technology', 'EET'),
    'BET-ECT': ('COE', 'Bachelor of Engineering Technology major in Electronics Technology', 'ECT'),
    'BET-MET-AT': ('COE', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, '
                          'Track: Automotive Technology', 'METAT'),
    'BET-MET-MT': ('COE', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, '
                          'Track: Mechanical Technology', 'METMT'),
    # CAS general-education faculty groups. Each is a "program" so its area coordinator can accept
    # "Instructor from: CAS" requests and assign its own teachers.
    'GE-MATH': ('CAS', 'GE Faculty - Mathematics', 'GEMATH'),
    'GE-SOCSCI': ('CAS', 'GE Faculty - Social Sciences', 'GESS'),
    'GE-ARTSHUM': ('CAS', 'GE Faculty - Arts and Humanities', 'GEAH'),
    'GE-NST': ('CAS', 'GE Faculty - Natural Sciences and Technology', 'GENST'),
}

GL = 'GL'

ROSTER = {
    'COE': {
        'BSECE': [
            ('ENGR. ROBERT R. BACARRO', ''),  # program chair
            ('DR. VRIAN JAY V. YLAYA', ''),
            ('ENGR. JEZREEL E. LOVETE', ''),
            ('ENGR. JAMES PAUL B. DEGAMON', ''),
            ('ENGR. SHARBALOUZE C. SINUGBUHAN', ''),  # check
        ],
        'BSEE': [
            ('ENGR. NEILS B. GALVE', ''),  # program chair
            ('ENGR. JEMIELOU M. FIDELES', ''),
            ('ENGR. VERNON V. LIZA', ''),
            ('ENGR. ANDY BONG F. NAVARRO', ''),
            ('ENGR. CHRISTOPHER B. ARGUELLES', ''),
            ('ENGR. AVA JILL Q. APILAN', ''),
        ],
        'BSCE': [
            ('DR. FEDERICO A. AVES JR.', ''),  # program chair
            ('DR. ROSANNE E. ANDALUZ', ''),
            ('ENGR. RICHARD A. BADIOLA', ''),
            ('ARCH. MARLON C. SOLLOSO', ''),
            ('ENGR. VIRNIE P. PORTUGUES', ''),
            ('ENGR. NOEL M. NASAYAO', ''),
            ('ENGR. YANMAR D. DEL ROSARIO', ''),
            ('ENGR. ELMARIO A. PEJAN', ''),
        ],
        'BSCPE': [
            ('ENGR. LUCILYN C. BORJA', ''),  # program chair
            ('DR. ANALYN S. MORITE', ''),
            ('DR. JERRY I. TELERON', ''),
            ('ENGR. GRACECHELL M. PASCUA', ''),
            ('ENGR. LEVI A. CORVERA', ''),
            ('ENGR. CATHERINE M. VERALLO', ''),  # CoE Dean
            ('ENGR. NIEL CARLO D. ASGAR', ''),
        ],
        'BET-EET': [
            ('ENGR. MARK MARVIN D. PAGLINAWAN', ''),  # program chair
            ('ENGR. KURT RENZEL B. ELLO', ''),  # chart lists him under "Engineering Technology"; program not stated
        ],
        'BET-ECT': [('DR. AUREA M. MADELO', '')],  # program chair
        'BET-MET-AT': [('MR. JOHNNY REY A. LIBAY', '')],  # program chair
        'BET-MET-MT': [('MR. EDGARDO C. MORALES', '')],  # program chair
    },
    'CTE': {
        'BEED': [
            ('DR. LUCILLE G. TANGUIHAN, PhD', 'Professor VI'),
            ('DR. MERLYN L. ESTOQUE, PhD', 'Associate Professor III'),
            ('DR. HAYDE D. FABROA, PhEdD', 'Associate Professor V'),
            ('DR. MARIA TAVITA Q. LUMINTAC, PhD', 'Professor VI'),
            ('DR. ELVIS P. PATULIN, PhD, EdD', 'Professor VI'),
            ('DR. RONITA E. TALINGTING, PhD', 'Professor VI'),
        ],
        'BSED-MATH': [
            ('AILYN B. CABA, MAMT', 'Associate Professor IV'),
            ('MARIA FE C. GUERRA', 'Associate Professor I'),
            ('DR. ADRIANO V. PATAC JR., PhD', 'Professor III'),
            ('ARCHIE P. URBIZTONDO, MA', 'Assistant Professor IV'),
        ],
        'BSED-FIL': [
            ('PILMORE M. CAUSING, MA', 'Associate Professor V'),
            ('DR. ELIZA E. BAYANG, PhD', 'Professor III'),
            ('DENZEL MARK A. CIRUELA, MAEd', 'Instructor III'),
            ('DR. GEMMA R. ESCULTOR, PhD', 'Associate Professor II'),
            ('GERALDINE A. SERDAN, MA', 'Assistant Professor IV'),
            ('LETECIA V. YMATA, MAEd', 'Assistant Professor III'),
        ],
        'BSED-ENG': [
            ('EDEN GLIFF P. SEBAG, MAEd', 'Associate Professor II'),
            ('IRYN E. CAVITE, MA', 'Associate Professor IV'),
            ('REMUEL M. COLES, MAEd', 'Associate Professor II'),
            ('KHIM J C. DOTILLOS, MAEd', 'Assistant Professor III'),  # check
            ('JANINE C. FRANCIA, MAEd', 'Instructor I'),
            ('DR. ALICIA Z. MAGHUYOP, EdD', 'Professor V'),
            ('LIEZEL D. OBENZA, MAEd', 'Instructor I'),
            ('DR. JOEWAREN R. SULIMA, PhD', 'Associate Professor V'),
            ('DR. JAYMARK V. FULGARINAS, EdD', 'Guest Lecturer', GL),
        ],
        'BSED-SCI': [
            ('DR. LEONIELYN G. MALICAY, PhD', 'Associate Professor V'),
            ('DR. MAURICIO S. ADLAON, PhD', 'Professor IV'),
            ('DR. EMMYLOU A. BORJA, EdD', 'Professor VI'),
            ('DR. LOUELLA S. DEGAMON, PhD', 'Associate Professor IV'),
            ('DR. MANNY P. EVIOTA, PhD', 'Associate Professor I'),
            ('MARIJUL B. JOVERO, MAEd', 'Associate Professor V'),
        ],
        'BTVTED': [  # photo was blurry: check all four
            ('MA. CRISANTA S. VASQUEZ, ME', 'Assistant Professor IV'),
            ('BERNADETTE P. BAGAIPO, ME', 'Assistant Professor IV'),
            ('GABRIEL P. LLAGOS JR., ME', 'Assistant Professor IV'),
            ('CLARISSA B. VILLAGONZO, ME', 'Assistant Professor III'),
        ],
        'BPED': [
            ('ELEANORE MITSU S. DELITO, MAEd', 'Associate Professor III'),
            ('LOVELITO G. ALIPAO, MSPE', 'Assistant Professor IV'),
            ('RICHARD E. ANDOY, MAEd-PE', 'Instructor III'),
            ('MARIA NENELY E. BONONO', 'Instructor I'),  # check
            ('JASON O. DAMULO, MSPE', 'Instructor I'),
            ('DR. DALNE M. DIVA, EdD', 'Instructor I'),  # check
            ('TITA P. VILLAMOR', 'Assistant Professor II'),
            ('LADY DIANNE A. REYES', 'Guest Lecturer', GL),
            ('ALBERT G. RUAYA', 'Guest Lecturer', GL),
        ],
    },
    'CAS': {
        'BSES': [
            ('ENGR. MEDIELYN M. ODTOJAN, MS', 'Assistant Professor III'),
            ('ROSELLE E. BERTULFO, MSTS', 'Assistant Professor I'),  # check
            ('ELMER R. CAUSING, MS', 'Instructor I'),
            ('JELLA MAE LESACA, MS', 'Instructor I'),
            ('JUNBON BARRIOS', 'Guest Lecturer', GL),
            ('WENDIE O. PANIAMOGAN', 'Guest Lecturer', GL),
        ],
        'BSMATH': [
            ('DR. MICHELLE T. PANGANDUYON, PhD', 'Associate Professor IV'),  # also GE Mathematics coordinator
            ('RUEL T. BUBA, MS', 'Associate Professor III'),
            ('DR. JULIUS G. CAADAN, PhD', 'Associate Professor V'),
            ('RICKY T. OSORIO, MAEd', 'Associate Professor I'),
            ('IRMALYN B. PAYMALAN, MS', 'Associate Professor IV'),
            ('DR. LOUIDA P. PATAC, PhD', 'Professor V'),  # CAS Dean
        ],
        'ABENG': [
            ('DR. ANNABELLE N. DIAZ, PhD', 'Associate Professor V'),
            ('MERDOLYN C. LLOREN, MAEd', 'Assistant Professor IV'),
            ('CRISTINE P. MADELO, MAEd', 'Associate Professor II'),
            ('DR. KRISTOPHER M. NGILANGIL, DALC', 'Assistant Professor IV'),  # check degree
            ('ALVIE ELMA C. PLAZA, MA', 'Assistant Professor II'),
            ('VANISSA E. VELARDE, MAEd', 'Associate Professor I'),  # also GE Arts & Humanities coordinator
        ],
        'GE-MATH': [
            ('DR. ROSEMARIE C. ARCAYA, PhD', 'Associate Professor V'),
            ('RHEA MAE C. BABAS, MAEd', 'Assistant Professor IV'),
            ('DR. JONATHAN C. MACABODBOD, PhD', 'Associate Professor IV'),
            ('DR. ADDIE L. ESCULTOR, PhD-TM', 'Guest Lecturer', GL),
        ],
        'GE-SOCSCI': [
            ('IRISH A. OXTERO, MST-SS', 'Assistant Professor III'),  # area coordinator
            ('LOUIE E. CUABO, MA', 'Instructor I'),
            ('PERLITA S. ESCALANTE, MAEd', 'Assistant Professor IV'),
            ('GRACE H. LEONG, MAEd', 'Assistant Professor I'),
            ('JUDEL D. PAREDES', 'Assistant Professor I'),
            ('PRINCESS GRACE A. RETITA, MA', 'Assistant Professor IV'),  # check
            ('FRANCIS ANTHONY BOTONA', 'Guest Lecturer', GL),  # check
            ('ELMO G. EDWIN, PhD', 'Guest Lecturer', GL),  # check
            ('LUCILA S. VIOLETA', 'Guest Lecturer', GL),  # check
            ('DR. LUCIHIDA M. DOCOY, PhDEd-TM', 'Associate Professor V'),
            ('DR. RAYMON P. ESPAÑOLA, PhD', 'Professor III'),
            ('JONAS ROBERT L. MIRANDA, MA', 'Professor III'),
            ('MARK NICKO S. PAQUIBOT', 'Instructor I'),
            ('DR. MATT E. SINACA, DevEdD', 'Associate Professor I'),  # check
            ('SULPECIO CAITUM JR.', 'Guest Lecturer', GL),
            ('SYZYGY HYRNZ F. LUNA', 'Guest Lecturer', GL),
            ('MARK HENRY REVIL', 'Guest Lecturer', GL),
        ],
        'GE-ARTSHUM': [
            ('FLORENCIA T. SULIMA, MAEd', 'Assistant Professor IV'),
            ('JHON STEVEN O. ESPENIDO', 'Guest Lecturer', GL),
            ('WILHELMINA M. LLAMERA', 'Guest Lecturer', GL),
            ('LIZA L. MONTEROS', 'Guest Lecturer', GL),
            ('JESSE JAMES T. SOMBRADO', 'Guest Lecturer', GL),
            ('REGINE C. YU', 'Guest Lecturer', GL),
        ],
        'GE-NST': [
            ('DR. ROLIT JOAN O. FEROL, PhD', 'Associate Professor II'),  # area coordinator
            ('JERRY T. CUADRADO, MS', 'Associate Professor II'),
            ('RANDEL B. RUAYA', 'Instructor I'),
            ('CATHERINE L. YANGSON', 'Assistant Professor II'),
            ('RALPH NICOLE L. BALUTAN', 'Guest Lecturer', GL),
            ('ALVIN F. CONSISTENTE', 'Guest Lecturer', GL),
            ('GEMILY ANN SUMANDO', 'Guest Lecturer', GL),
            ('PHOELYN ZAMUDIO', 'Guest Lecturer', GL),
            ('PRUDENCE PEACE BUSTAMANTE, MS', 'Assistant Professor II'),
            ('ROSALIA L. HUGO, MAEd', 'Assistant Professor I'),
            ('ALNIE E. NEMENZO, MS', 'Associate Professor V'),
            ('JOMARIE L. SECLON, MS', 'Assistant Professor IV'),
            ('KENNY JAMES A. CUBERO, MS', 'Guest Lecturer', GL),
            ('JESSIE D. RIVERAL', 'Guest Lecturer', GL),
        ],
    },
}
