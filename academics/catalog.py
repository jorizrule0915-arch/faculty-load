"""Suggested degree programs per college, used by the program search on Programs & Accounts.

Typing "civil" there suggests BS Civil Engineering under COE even before it exists; picking it creates the
program. This is only a list of suggestions — edit it freely (add, remove or rename entries). Anything not
listed can still be added by hand with "1 · Add program".

Each entry: college code, program code (unique, max 20 chars), full name, section prefix (max 10 chars, used
in section codes such as CE1A), and extra search words (nicknames, abbreviations).
"""

# College names, used when a fresh installation creates a college (python manage.py load_curriculum).
COLLEGES = {
    'COE': 'College of Engineering',
    'CCIS': 'College of Computing and Information Sciences',
    'CTE': 'College of Teacher Education',
    'CBT': 'College of Business and Technology',
    'CAS': 'College of Arts and Sciences',
    'CAAS': 'College of Agri-fisheries and Allied Sciences',
    'COT': 'College of Technology',
    'GS': 'Graduate School',
}

PROGRAMS = [
    # College of Engineering
    ('COE', 'BSCE', 'Bachelor of Science in Civil Engineering', 'CE', 'civil ce'),
    ('COE', 'BSCPE', 'Bachelor of Science in Computer Engineering', 'CPE', 'computer cpe compeng coe'),
    ('COE', 'BSEE', 'Bachelor of Science in Electrical Engineering', 'EE', 'electrical ee'),
    ('COE', 'BSECE', 'Bachelor of Science in Electronics Engineering', 'ECE', 'electronics ece ect'),
    ('COE', 'BSME', 'Bachelor of Science in Mechanical Engineering', 'ME', 'mechanical me mech'),
    ('COE', 'BSMINE', 'Bachelor of Science in Mining Engineering', 'MINE', 'mining em mine'),
    ('COE', 'BSGE', 'Bachelor of Science in Geodetic Engineering', 'GE', 'geodetic ge surveying'),
    ('COE', 'BSIE', 'Bachelor of Science in Industrial Engineering', 'IE', 'industrial ie'),
    ('COE', 'BET-EET', 'Bachelor of Engineering Technology major in Electrical Technology', 'EET', 'bet electrical technology beet eet'),
    ('COE', 'BET-ECT', 'Bachelor of Engineering Technology major in Electronics Technology', 'ECT', 'bet electronics technology bexet ect'),
    ('COE', 'BET-MET-AT', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, Track: Automotive Technology', 'METAT', 'bet automotive baet met'),
    ('COE', 'BET-MET-MT', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, Track: Mechanical Technology', 'METMT', 'bet mechanical bmet machining met'),
    ('COE', 'BET-MET-ART', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, Track: Air-conditioning and Refrigeration Technology', 'METART', 'bet refrigeration aircon hvacr rac met'),
    ('COE', 'BET-MET-WAFT', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, Track: Welding and Fabrication Technology', 'METWAFT', 'bet welding fabrication waft met'),
    # College of Computing and Information Sciences
    ('CCIS', 'BSIT', 'Bachelor of Science in Information Technology', 'IT', 'it infotech information technology'),
    ('CCIS', 'BSCS', 'Bachelor of Science in Computer Science', 'CS', 'cs comsci compsci computer science'),
    ('CCIS', 'BSIS', 'Bachelor of Science in Information Systems', 'IS', 'is infosys information systems'),
    # College of Teacher Education
    ('CTE', 'BEED', 'Bachelor of Elementary Education', 'BEED', 'elementary educ education teacher'),
    ('CTE', 'BSED-ENG', 'Bachelor of Secondary Education major in English', 'EDENG', 'secondary educ english bsed'),
    ('CTE', 'BSED-MATH', 'Bachelor of Secondary Education major in Mathematics', 'EDMATH', 'secondary educ math bsed'),
    ('CTE', 'BSED-SCI', 'Bachelor of Secondary Education major in Science', 'EDSCI', 'secondary educ science bsed'),
    ('CTE', 'BSED-FIL', 'Bachelor of Secondary Education major in Filipino', 'EDFIL', 'secondary educ filipino bsed'),
    ('CTE', 'BSED-SS', 'Bachelor of Secondary Education major in Social Studies', 'EDSS', 'secondary educ social studies bsed'),
    ('CTE', 'BTLED', 'Bachelor of Technology and Livelihood Education', 'BTLED', 'tle technology livelihood educ'),
    ('CTE', 'BTVTED', 'Bachelor of Technical-Vocational Teacher Education', 'BTVTED', 'techvoc technical vocational educ'),
    ('CTE', 'BPED', 'Bachelor of Physical Education', 'BPED', 'pe physical education educ'),
    ('CTE', 'BECED', 'Bachelor of Early Childhood Education', 'BECED', 'early childhood preschool educ'),
    # College of Business and Technology
    ('CBT', 'BSACC', 'Bachelor of Science in Accountancy', 'ACC', 'accountancy accounting cpa bsa'),
    ('CBT', 'BSBA-MM', 'Bachelor of Science in Business Administration major in Marketing Management', 'BAMM', 'business admin marketing bsba'),
    ('CBT', 'BSBA-FM', 'Bachelor of Science in Business Administration major in Financial Management', 'BAFM', 'business admin finance financial bsba'),
    ('CBT', 'BSBA-HRM', 'Bachelor of Science in Business Administration major in Human Resource Management', 'BAHRM', 'business admin human resource hr bsba'),
    ('CBT', 'BSHM', 'Bachelor of Science in Hospitality Management', 'HM', 'hospitality hotel restaurant hrm hm'),
    ('CBT', 'BSTM', 'Bachelor of Science in Tourism Management', 'TM', 'tourism tm'),
    ('CBT', 'BSOA', 'Bachelor of Science in Office Administration', 'OA', 'office administration oa'),
    ('CBT', 'BSENTREP', 'Bachelor of Science in Entrepreneurship', 'ENTREP', 'entrepreneurship business'),
    ('CBT', 'BSINDTECH', 'Bachelor of Science in Industrial Technology', 'INDT', 'industrial technology indtech bsit'),
    # College of Technology (shown only if a college with code COT is added)
    ('COT', 'BET', 'Bachelor of Engineering Technology', 'BET', 'engineering technology et tech'),
    ('COT', 'BAET', 'Bachelor of Automotive Engineering Technology', 'BAET', 'automotive auto engineering technology tech'),
    ('COT', 'BEET', 'Bachelor of Electrical Engineering Technology', 'BEET', 'electrical engineering technology tech'),
    ('COT', 'BEXET', 'Bachelor of Electronics Engineering Technology', 'BEXET', 'electronics engineering technology tech'),
    # College of Arts and Sciences
    ('CAS', 'BSMATH', 'Bachelor of Science in Mathematics', 'MATH', 'math mathematics'),
    ('CAS', 'BSBIO', 'Bachelor of Science in Biology', 'BIO', 'biology bio'),
    ('CAS', 'BSES', 'Bachelor of Science in Environmental Science', 'ES', 'environmental science envi'),
    ('CAS', 'BSCHEM', 'Bachelor of Science in Chemistry', 'CHEM', 'chemistry chem'),
    ('CAS', 'BSPSYCH', 'Bachelor of Science in Psychology', 'PSYCH', 'psychology psych'),
    ('CAS', 'ABEL', 'Bachelor of Arts in English Language', 'ABEL', 'english language ab arts abeng'),
    ('CAS', 'ABPOLSCI', 'Bachelor of Arts in Political Science', 'POLSCI', 'political science polsci ab arts'),
    ('CAS', 'BSSW', 'Bachelor of Science in Social Work', 'SW', 'social work sw'),
    # College of Agri-fisheries and Allied Sciences
    ('CAAS', 'BSA', 'Bachelor of Science in Agriculture', 'AGRI', 'agriculture agri'),
    ('CAAS', 'BSFI', 'Bachelor of Science in Fisheries', 'FI', 'fisheries fish bsfi'),
    ('CAAS', 'BSAF', 'Bachelor of Science in Agroforestry', 'AF', 'agroforestry forestry'),
    ('CAAS', 'BSMB', 'Bachelor of Science in Marine Biology', 'MB', 'marine biology'),
    ('CAAS', 'BAT', 'Bachelor of Agricultural Technology', 'BAT', 'agricultural technology agri tech'),
    # Graduate School
    ('GS', 'PhD-TEM', 'Doctor of Philosophy in Technology Education and Management', 'PHDTEM', 'phd doctorate technology education management graduate'),
    ('GS', 'MAED-ENG', 'Master of Arts in Education major in English', 'MAENG', 'maed masters english graduate'),
    ('GS', 'MAED-FIL', 'Master of Arts in Education major in Filipino', 'MAFIL', 'maed masters filipino graduate'),
    ('GS', 'MAED-GENSCI', 'Master of Arts in Education major in General Science', 'MAGSCI', 'maed masters science graduate'),
    ('GS', 'MAME', 'Master of Arts in Mathematics Education', 'MAME', 'masters mathematics math education graduate'),
    ('GS', 'MIE-AT', 'Master in Industrial Education major in Automotive Technology', 'MIEAT', 'mie masters industrial automotive graduate'),
    ('GS', 'MIE-ELT', 'Master in Industrial Education major in Electrical Technology', 'MIEELT', 'mie masters industrial electrical graduate'),
    ('GS', 'MIE-ELX', 'Master in Industrial Education major in Electronics Technology', 'MIEELX', 'mie masters industrial electronics graduate'),
    ('GS', 'MIE-ADT', 'Master in Industrial Education major in Architectural Drafting Technology', 'MIEADT', 'mie masters industrial drafting graduate'),
    ('GS', 'MIE-MT', 'Master in Industrial Education major in Mechanical Technology', 'MIEMT', 'mie masters industrial mechanical graduate'),
    ('GS', 'MIE-FT', 'Master in Industrial Education major in Food Technology', 'MIEFT', 'mie masters industrial food graduate'),
    ('GS', 'MIE-IA', 'Master in Industrial Education major in Industrial Arts', 'MIEIA', 'mie masters industrial arts graduate'),
    ('GS', 'MIT', 'Master in Information Technology', 'MIT', 'masters information technology it graduate'),
]


def suggestions(colleges):
    """Catalog entries whose college exists, as dicts for the page. `colleges` maps college code -> College."""
    out = []
    for college, code, name, prefix, words in PROGRAMS:
        c = colleges.get(college)
        if c:
            out.append({'college': c.code, 'college_id': c.pk, 'code': code, 'name': name,
                        'prefix': prefix, 'words': words})
    return out


def find(code):
    """The catalog entry for a program code, or None."""
    code = (code or '').strip().upper()
    for college, c, name, prefix, words in PROGRAMS:
        if c == code:
            return {'college': college, 'code': c, 'name': name, 'prefix': prefix}
    return None
