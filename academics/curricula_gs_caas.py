"""Official prospectuses of the Graduate School and CAAS (from the CDO monitoring sheet), same format as curricula.py.

Graduate programs: the new ("2025 Curricula") ones are effective A.Y. 2025-2026. The old (2022) graduate
prospectuses list courses by category only, without year or semester; here they are placed in printed order into
the same semester loads as the new curriculum. Thesis/dissertation writing needs no room.
Where a prospectus offers a list of cognates/electives to choose from, the system has one slot per required course
("Cognate 1", ...) whose title names the choices.
"""
from .curricula import NEW_COLLEGES, NEW_PROGRAMS, PREFIX, add, add_old

GS_NEW = ('2025 Curricula', 2025)
OLD22 = ('2022 Curricula', 2022)

NEW_COLLEGES.update({
    'GS': 'Graduate School',
    'CAAS': 'College of Agri-fisheries and Allied Sciences',
})
NEW_PROGRAMS.update({
    'PhD-TEM': ('Doctor of Philosophy in Technology Education and Management', 'GS'),
    'MAED-ENG': ('Master of Arts in Education major in English', 'GS'),
    'MAED-FIL': ('Master of Arts in Education major in Filipino', 'GS'),
    'MAED-GENSCI': ('Master of Arts in Education major in General Science', 'GS'),
    'MAME': ('Master of Arts in Mathematics Education', 'GS'),
})
PREFIX.update({
    'PhD-TEM': 'PHDTEM', 'MAED-ENG': 'MAENG', 'MAED-FIL': 'MAFIL', 'MAED-GENSCI': 'MAGSCI', 'MAME': 'MAME',
})

# ============================================================================ Graduate School

# PhD TEM — CMO 15 s. 2019, effective A.Y. 2025-2026.
add('PhD-TEM', *GS_NEW, OLD22, """
## 1 1st
EDUC 301 | Philosophical and Sociocultural Perspectives in Technology Education and Management | 3 | 0
EDUC 302 | Quantitative Research Designs and Methodology for Technology | 3 | 0
EDUC 304 | Multivariate Statistics | 3 | 0
## 1 2nd
EDUC 303 | Qualitative Research Designs and Methodology for Technology | 3 | 0
DTEM 301 | Technology Risk Management | 3 | 0
## 2 1st
DTEM 302 | Ecology of Technology and Industry | 3 | 0
DTEM 303 | Innovation Development, Management and Evaluation | 3 | 0
DTEM 304 | Advanced Curriculum Development and Instructional Design | 3 | 0
## 2 2nd
DTEM 305 | Technology Education Policy and Strategy | 3 | 0
DTEM 306 | Total Quality Management | 3 | 0
## 3 1st
EDUC 398 | Dissertation Writing 1 | 6 | 0 | noroom
## 3 2nd
EDUC 399 | Dissertation Writing 2 | 6 | 0 | noroom
""")
# Old PhD major in Technology Management (A.Y. 2022-2023), categories only.
add_old('PhD-TEM', """
## 1 1st
TM 501 | Philosophy and Educational Foundation of Technology and Management | 3 | 0
TM 502 | Ecology of Technology/Industry | 3 | 0
TM 503 | Advanced Statistics for Technology | 3 | 0
## 1 2nd
TM 504 | Quantitative Research Methods for Technology | 3 | 0
TM 505 | Qualitative Research Methods for Technology | 3 | 0
## 2 1st
TM 506 | Technology Risk Management | 3 | 0
TM 507 | Financial Analysis and Management | 3 | 0
TM 508 | Theories, Principles and Practice of Technology and Skills Development | 3 | 0
## 2 2nd
TM 509 | Industrial Corporate Planning and Management | 3 | 0
TM 510 | Production and Total Quality Management | 3 | 0
## 3 1st
TM 511 | Dissertation I | 6 | 0 | noroom
## 3 2nd
TM 512 | Dissertation II | 6 | 0 | noroom
""")

# MAEd English — CMO 15 s. 2019, effective A.Y. 2025-2026. One cognate (3 units) from EDEN 205-209.
# Bridging courses (BCBEED/BCAB, only for students without an English/Education background) are not included.
add('MAED-ENG', *GS_NEW, OLD22, """
## 1 1st
EDUC 201 | Philosophical and Sociocultural Perspectives in Education | 3 | 0
EDUC 202 | Educational Research Designs and Techniques | 3 | 0
EDUC 203 | Data Analysis in Educational Research | 3 | 0
EDEN 201 | Socio-phonetics and Phonological Variation in Global Contexts | 3 | 0
## 1 2nd
EDEN 202 | Innovative Approaches in Teaching English as a Second Language | 3 | 0
EDEN 203 | Development and Evaluation of Instructional Materials (IMs) for English Language Education | 3 | 0
EDEN 204 | Advanced Syntax and Morphology of Contemporary English | 3 | 0
Cognate 1 | Cognate (one of EDEN 205 Literary Criticism, 206 Grammar, 207 Reading, 208 Assessment, 209 Special Topics) | 3 | 0
## 2 1st
EDUC 298 | Thesis Writing I | 3 | 0 | noroom
## 2 2nd
EDUC 299 | Thesis Writing II | 3 | 0 | noroom
""")
# Old MAEd English (A.Y. 2022-2023), categories only. Two cognates (6 units) from ENG 206-209.
add_old('MAED-ENG', """
## 1 1st
ENG 200 | English Language Proficiency | 3 | 0
EDUC 201 | Philosophy of Education | 3 | 0
EDUC 202 | Advanced Research Methodology | 3 | 0
EDUC 203 | Advanced Educational Statistics | 3 | 0
## 1 2nd
ENG 201 | Teaching English as a Second Language | 3 | 0
ENG 202 | Phonology of English | 3 | 0
ENG 203 | Structure of Present-Day English | 3 | 0
ENG 204 | Grammatical Models | 3 | 0
## 2 1st
ENG 205 | Literary Theories and Criticism | 3 | 0
Cognate 1 | Cognate (one of ENG 206 Multilingualism Education, 207 Morphology and Syntax, 208 Language and Culture, 209 Introduction to Linguistics) | 3 | 0
Cognate 2 | Cognate (another of ENG 206-209) | 3 | 0
## 2 2nd
EDUC 204 | Thesis Writing I | 3 | 0 | noroom
## 2 summer
EDUC 205 | Thesis Writing II | 3 | 0 | noroom
""")

# MAEd Filipino — CMO 15 s. 2019, effective A.Y. 2025-2026. Two cognates (6 units, per the 1-2 sub-total) from
# EDFI 204-208. Bridging courses (EDFI 200a, for BEED graduates) are not included.
add('MAED-FIL', *GS_NEW, OLD22, """
## 1 1st
EDUC 201 | Philosophical and Sociocultural Perspectives in Education | 3 | 0
EDUC 202 | Educational Research Designs and Techniques | 3 | 0
EDUC 203 | Data Analysis in Educational Research | 3 | 0
EDFI 201 | Mga Kontemporaryong Isyu sa Gramatika at Estruktura ng Wika | 3 | 0
## 1 2nd
EDFI 202 | Mga Makabagong Kalakaran at Pamamaraan sa Pagtuturo ng Filipino | 3 | 0
EDFI 203 | Disenyo, Pagbuo at Ebalwasyon ng mga Kagamitang Panturo sa Filipino | 3 | 0
Cognate 1 | Cognate (one of EDFI 204 Paghahambing na Pag-aaral, 205 Panitikan at Wika ng Mindanao, 206 Pagsasaling Wika, 207 Kontemporaryong Literatura, 208 Mga Epiko at Poklor) | 3 | 0
Cognate 2 | Cognate (another of EDFI 204-208) | 3 | 0
## 2 1st
EDUC 298 | Thesis Writing I | 3 | 0 | noroom
EDUC 299 | Thesis Writing II | 3 | 0 | noroom
""")
# Old MAEd Filipino (A.Y. 2022-2023), categories only.
add_old('MAED-FIL', """
## 1 1st
CS 200 | Computer Education, Word Processing and Internet | 3 | 0
EDUC 201 | Philosophy of Education | 3 | 0
EDUC 202 | Lawak ng Pananaliksik (Research Methodology) | 3 | 0
EDUC 203 | Educational Statistics | 3 | 0
## 1 2nd
FIL 210 | Kayarian ng Filipino | 3 | 0
FIL 211 | Pagtuturo ng Filipino | 3 | 0
FIL 212 | Pagsasaling-wika | 3 | 0
FIL 213 | Malikhaing Pagsulat | 3 | 0
## 2 1st
FIL 214 | Pagtuturo ng Filipino Bilang Pangalawang Wika | 3 | 0
FIL 215 | Paglinang ng Filipino at Paghambing na Pag-aaral ng mga Prinsipal na Wika sa Pilipinas | 3 | 0
FIL 216 | Mga Inobatibong Pagdulog at Istratehiya sa Pagtuturo ng Wika | 3 | 0
## 2 2nd
EDUC 204 | Thesis Writing I | 3 | 0 | noroom
## 2 summer
EDUC 205 | Thesis Writing II | 3 | 0 | noroom
""")

# MAEd General Science — CMO 15 s. 2019, effective A.Y. 2025-2026. One elective (3 units) from EDSCI 204-209
# (EDSCI 204 is printed twice: IMs development as a major course and Special Topics as an elective).
# Bridging courses (EDSCI 200a-c, for BEED graduates) are not included.
add('MAED-GENSCI', *GS_NEW, OLD22, """
## 1 1st
EDUC 201 | Philosophical and Sociocultural Perspectives in Education | 3 | 0
EDUC 202 | Educational Research Designs and Techniques | 3 | 0
EDUC 203 | Data Analysis in Educational Research | 3 | 0
EDSCI 201 | Advanced Field Ecology and Sustainable Environment | 3 | 0
## 1 2nd
EDSCI 202 | Advanced Biology in Science Teaching | 3 | 0
EDSCI 203 | Advanced Physical and Earth Sciences in Science Teaching | 3 | 0
EDSCI 204 | Development and Evaluation of IMs for Science Education | 3 | 0
Elective 1 | Elective (one of Special Topics in Teaching, Learning and School Leadership, EDSCI 205 Genetics, 206 Modern Physics, 207 Evolutionary Biology, 208 Chemistry, 209 Physiology and Anatomy) | 3 | 0
## 2 1st
EDUC 298 | Thesis Writing I | 3 | 0 | noroom
## 2 2nd
EDUC 299 | Thesis Writing II | 3 | 0 | noroom
""")
# Old MAEd General Science (A.Y. 2022-2023), categories only. G.S 214 has no units printed; 3, per the 39-unit total.
add_old('MAED-GENSCI', """
## 1 1st
MAED 101 | History and Philosophy of Science and Mathematics | 3 | 0
MAED 102 | Advanced Educational Statistics | 3 | 0
MAED 103 | Advanced Educational Research (Research in Science) | 3 | 0
GS 211 | Advanced Field Ecology | 3 | 0
## 1 2nd
GS 212 | Advanced Biology | 3 | 0
GS 213 | Earth Science in Science Teaching | 3 | 0
GS 214 | Applied Chemistry | 3 | 0
GS 215 | Applied Physics | 3 | 0
## 2 1st
GS 216 | Investigatory Project in Science Teaching | 3 | 0
GS 217 | Environmental Science | 3 | 0
GS 218 | New Trends in Science Teaching | 3 | 0
## 2 2nd
MAED 104 | Thesis Writing I | 3 | 0 | noroom
## 2 summer
MAED 105 | Thesis Writing II | 3 | 0 | noroom
""")

# MA Mathematics Education — CMO 15 s. 2019, effective A.Y. 2025-2026. One cognate (3 units) from EDMATH 205-209.
# Bridging courses (BRIDG 101-104, 201-204) are not included.
add('MAME', *GS_NEW, OLD22, """
## 1 1st
EDUC 201 | Philosophical and Sociocultural Perspectives in Education | 3 | 0
EDUC 202 | Educational Research Designs and Techniques | 3 | 0
EDUC 203 | Data Analysis in Educational Research | 3 | 0
EDMATH 201 | Inclusive and Equitable Practices in Mathematics Education | 3 | 0
## 1 2nd
EDMATH 202 | Research Topics in Teaching Algebra, Analysis, Statistics, Probability, and Geometry | 3 | 0
EDMATH 203 | Development and Evaluation of IMs for Mathematics Education | 3 | 0
EDMATH 204 | Technology Integration for Math Education | 3 | 0
Cognate 1 | Cognate (one of EDMATH 205 Action Research, 206 Psychology of Math Learning, 207 Curriculum Design, 208 Ethnomathematics, 209 Special Topics) | 3 | 0
## 2 1st
EDUC 298 | Thesis Writing I | 3 | 0 | noroom
## 2 2nd
EDUC 299 | Thesis Writing II | 3 | 0 | noroom
""")
# Old MA MathEd (A.Y. 2022-2023), categories only. Math 201, Educ 202 and the elective are each one choice from a list.
add_old('MAME', """
## 1 1st
EDUC 101 | Philosophical Perspectives in Educational Research | 3 | 0
EDUC 102 | Curriculum Design and Analysis | 3 | 0
EDUC 103 | Quantitative Analysis in Education Research | 3 | 0
EDUC 104 | Qualitative Methods in Education Research | 3 | 0
## 1 2nd
MATH 201 | Special Topics in Mathematics (Algebra, Discrete Mathematics, Number Theory, Statistics or Calculus) | 3 | 0
EDUC 202 | Special Topics in Mathematics Education | 3 | 0
EDUC 203 | Research in Mathematics Education I | 3 | 0
Elective 1 | Elective (one of Educ 301, 302, 303 Seminars) | 3 | 0
## 2 1st
EDUC 204 | Research in Mathematics Education II | 3 | 0
## 2 2nd
EDUC 401 | Thesis 1 | 3 | 0 | noroom
## 2 summer
EDUC 402 | Thesis 2 | 3 | 0 | noroom
""")

# Master in Industrial Education — CMO 15 s. 2019, effective A.Y. 2025-2026. All majors share one structure and
# differ only in their three major courses. The thesis semesters are printed under "Third Year" right after the
# 1st-year summer; recorded as the 2nd year (a 2-year program like the other masters).
# The old (A.Y. 2022-2023) MIE prospectuses list categories only; Industrial Component (108 hours) is off-campus
# (noroom) and the elective is one of MIE 203-205. No old MIE-FT prospectus is linked in the sheet.
MIE = {
    # code: (name, section prefix, new major courses, old specialization courses)
    'MIE-AT': ('Automotive Technology', 'MIEAT',
               [('AUTO 201', 'Engine Servicing Management (Gas & Diesel)'), ('AUTO 202', 'Electronic Body Management'),
                ('AUTO 203', 'Hybrid Car Management and Servicing')],
               ['AT 1 - Engine Servicing Management (Gas and Diesel)', 'AT 2 - Electronic Body Management',
                'AT 3 - Hybrid Car Management and Servicing']),
    'MIE-ELT': ('Electrical Technology', 'MIEELT',
                [('ELT 201', 'Advanced Electrical Systems and Energy Management'),
                 ('ELT 202', 'Renewable Energy Systems and Applications in Industrial Education'),
                 ('ELT 203', 'Smart Grid Technologies and Intelligent Energy Solutions')],
                ['ELC 1 - PLC', 'ELC 2 - Electro-pneumatics and Control', 'ELC 3 - Micro-controller Systems']),
    'MIE-ELX': ('Electronics Technology', 'MIEELX',
                [('ELX 201', 'Microcontroller and Embedded Systems Design'),
                 ('ELX 202', 'Industrial Automation and Control Systems in Education'),
                 ('ELX 203', 'Smart Technologies and Innovations in Industrial Education')],
                ['ELX 1 - Microprocessor and Microcontrollers', 'ELX 2 - Robotics', 'ELX 3 - Nanotechnology']),
    'MIE-ADT': ('Architectural Drafting Technology', 'MIEADT',
                [('ADT 201', 'School Buildings Planning'), ('ADT 202', 'Government Building Planning'),
                 ('ADT 203', 'Transportation, Buildings, and Facilities Planning')],
                ['ADT 1 - Elementary and Secondary Building Planning', 'ADT 2 - College and University Facilities Planning',
                 'ADT 3 - Government Building Planning']),
    'MIE-MT': ('Mechanical Technology', 'MIEMT',
               [('MT 201', 'Manufacturing Process using Conventional Machines'), ('MT 202', 'Advanced CNC Programming'),
                ('MT 203', 'Advanced Machining')],
               ['MT 1 - Manufacturing Process using Conventional Machines', 'MT 2 - CNC Programming',
                'MT 3 - Advanced Machining']),
    'MIE-FT': ('Food Technology', 'MIEFT',
               [('FT 201', 'Food Safety and Quality Control'), ('FT 202', 'Advanced Food Processing'),
                ('FT 203', 'Advanced Cookery')],
               None),
    'MIE-IA': ('Industrial Arts', 'MIEIA',
               [('IA 201', 'Advanced Studies in Materials and Processes'), ('IA 202', 'Industrial Design and Product Innovation'),
                ('IA 203', 'Technology Integration in Industrial Systems')],
               ['IA 1 - Advanced Electricity and Electronics', 'IA 2 - Advanced Automotive and Welding Fabrication',
                'IA 3 - Metal working, Woodworking and Graphics Arts']),
}
for _code, (_major, _prefix, _new, _old) in MIE.items():
    NEW_PROGRAMS[_code] = (f'Master in Industrial Education major in {_major}', 'GS')
    PREFIX[_code] = _prefix
    (m1, t1), (m2, t2), (m3, t3) = _new
    add(_code, *GS_NEW, OLD22 if _old else None, f"""
## 1 1st
EDUC 201 | Philosophical and Sociocultural Perspectives in Education | 3 | 0
EDUC 202 | Education Research Designs and Techniques | 3 | 0
EDUC 203 | Data Analysis in Educational Research | 3 | 0
{m1} | {t1} | 3 | 0
## 1 2nd
{m2} | {t2} | 3 | 0
{m3} | {t3} | 3 | 0
EDIND 201 | Project Development and Evaluation | 3 | 0
EDIND 202 | Technology Incubation with Intellectual Property Management | 3 | 0
## 1 summer
EDIND 203 | Management of Facilities and Equipment for Industrial, Livelihood, and Technical-Vocational Education | 3 | 0
EDIND 204 | Development and Evaluation of IMs for Industrial, Livelihood, and Technical-Vocational Education | 3 | 0
## 2 1st
EDUC 298 | Thesis Writing 1 | 3 | 0 | noroom
## 2 2nd
EDUC 299 | Thesis Writing 2 | 3 | 0 | noroom
""")
    if _old:
        o1, o2, o3 = _old
        add_old(_code, f"""
## 1 1st
MIE 200 | Research for Technology | 3 | 0
MIE 201 | Statistics for Technology | 3 | 0
MIE 202 | Philo-Socio Foundations of Education with Trends and Issues in Industrial Education | 3 | 0
MIE 210 | {o1} | 3 | 0
## 1 2nd
MIE 211 | {o2} | 3 | 0
MIE 212 | {o3} | 3 | 0
MIE 213 | Technology Incubation Management | 3 | 0
MIE 214 | Curriculum Design and Analysis | 3 | 0
## 1 summer
MIE IC | Industrial Component (108 hours) | 3 | 0 | noroom
Elective 1 | Elective (one of MIE 203 Seminar on Intellectual Property, 204 Seminar on OJT Management, 205 Management of Tech-Voc Facilities and Equipment) | 3 | 0
## 2 1st
TW I | Thesis Writing 1 | 3 | 0 | noroom
## 2 2nd
TW II | Thesis Writing 2 | 3 | 0 | noroom
""")

# MIT — CMO 15 s. 2019, effective A.Y. 2025-2026. 2nd year 1st sem is one track (Data Science: MIT 231-233, or Full
# Stack Development: MIT 241-243); one slot per course. Capstone needs no room.
NEW_PROGRAMS['MIT'] = ('Master in Information Technology', 'GS')
PREFIX['MIT'] = 'MIT'
add('MIT', *GS_NEW, OLD22, """
## 1 1st
MIT 211 | Advanced Operating Systems and Networking | 3 | 0
MIT 212 | Advanced Database Systems | 3 | 0
MIT 213 | Advanced Systems Design and Implementation | 3 | 0
## 1 2nd
MIT 224 | Technology and Project Management | 3 | 0
MIT 225 | Full Stack Web Development | 3 | 0
MIT 226 | Data Science | 3 | 0
## 2 1st
Track 1 | Track course 1 (MIT 231 Machine Learning or MIT 241 Advanced Full Stack Frameworks and Architectures) | 3 | 0
Track 2 | Track course 2 (MIT 232 Deep Learning or MIT 242 Scalable Application Deployment and DevOps for Full Stack) | 3 | 0
Track 3 | Track course 3 (MIT 233 or MIT 243 Special Topics) | 3 | 0
## 2 2nd
MIT 251 | Capstone Project | 3 | 0 | noroom
""")
# Old MIT (A.Y. 2022-2023), categories only. Specialization is one track (Data Science MITDS 201-204 or Intelligent
# Systems MITIS 201-204), 12 units.
add_old('MIT', """
## 1 1st
MIT 101 | Advanced Operating System and Networking | 3 | 0
MIT 102 | Advanced Database Systems | 3 | 0
MIT 103 | Advanced Systems Design and Implementation | 3 | 0
## 1 2nd
MIT 104 | Technology and Project Management | 3 | 0
MIT 105 | Advanced Web Applications Development | 3 | 0
MIT 106 | Research Methods | 3 | 0
## 2 1st
Track 1 | Track course 1 (MITDS 201 Data Science 1 or MITIS 201 Intelligent Systems 1) | 3 | 0
Track 2 | Track course 2 (MITDS 202 Data Science 2 or MITIS 202 Intelligent Systems 2) | 3 | 0
Track 3 | Track course 3 (MITDS 203 Data Science 3 or MITIS 203 Intelligent Systems 3) | 3 | 0
Track 4 | Track course 4 (MITDS 204 Data Science 4 or MITIS 204 Intelligent Systems 4) | 3 | 0
## 2 2nd
MIT 301 | Capstone Project 1 | 3 | 0 | noroom
## 2 summer
MIT 302 | Capstone Project 2 | 3 | 0 | noroom
""")

# ============================================================================ CAAS

NEW_PROGRAMS.update({
    'BSA': ('Bachelor of Science in Agriculture', 'CAAS'),
})
PREFIX.update({'BSA': 'AGRI'})

# BSA — CMO 23 s. 2021, effective A.Y. 2024-2025 (the sheet lists the 2025 prospectus as pending submission).
# No older curriculum in the sheet. Practicum, OJT and the Major Farm Practice (thesis) are off-room work.
# 4-2 prints a lec sub-total of 2; the rows add to 9 units.
add('BSA', '2024 Curricula', 2024, None, """
## 1 1st
Agri 1 | Introduction to Agriculture | 3 | 0
Chem 1 | Principles of Chemistry | 2 | 1
GE Math | Mathematics in the Modern World | 3 | 0
GE Purcomm | Purposive Communication | 3 | 0
An Sci 1 | Introduction to Animal Science | 2 | 1
Crop Sci 1 | Principles of Crop Production | 2 | 1
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | ROTC 1/CWTS 1 | 3 | 0 | noroom
## 1 2nd
Crop Prot 1 | Principles of Crop Protection | 2 | 1
An Sci 2 | Introduction to Livestock and Poultry Production | 2 | 1
Crop Sci 2 | Practices of Crop Science and Management | 2 | 1
Soils 1 | Principles of Soil Science | 2 | 1
GE Uself | Understanding the Self | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE LiTE | Living in IT Era | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | ROTC 2/CWTS 2 | 3 | 0 | noroom
## 1 summer
Practicum | Agriculture Skills Development (240 hours) | 0 | 3 | noroom
## 2 1st
ELP | English Language Proficiency | 3 | 0
Agric 2 | Introduction to Organic Agriculture | 3 | 0
Crop Prot 2 | Approaches and Practices in Pest Management | 2 | 1
Soils 2 | Soil Fertility, Conservation and Management | 2 | 1
An Sci 3 | Slaughter of Animals and Animal Products Processing | 2 | 1
Ag Eng 1 | Basic Farm Machineries, Mechanization and Water Management | 2 | 1
Ag Ext 1 | Principles of Agricultural Extension and Communication | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
Chem 2 | Organic Chemistry | 2 | 1
GE GenSoc | Gender and Society | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
Ag Econ 1 | Principles of Agricultural Entrepreneurship and Enterprise Development | 3 | 0
Ag Gen 1 | Principles of Genetics | 2 | 1
PHT 1 | Post Harvest Handling and Seed Technology | 2 | 1
Envi Sci | Natural Resource and Environmental Management | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
Agric 4 | Methods of Agricultural Research | 3 | 0
GE PepEarth | Peoples Earth and Ecosystem | 3 | 0
Crop Prot 3 | Beneficial Arthropods and Microorganism | 2 | 1
Crop Sci 3 | Farming Systems | 2 | 1
An Sci 4 | Poultry Production and Management | 2 | 1
GE Eth | Ethics | 3 | 0
GE His | Philippine History | 3 | 0
Agric 3 | Introduction to Agricultural Policy and Development | 3 | 0
## 3 2nd
Ag Econ 2 | Introduction to Agriculture Commodity Systems | 3 | 0
Crop Prot 4 | General Physiology and Toxicology | 2 | 1
Crop Sci 4 | Crop Physiology | 2 | 1
An Sci 5 | Swine Production and Management | 2 | 1
An Sci 6 | Ruminants Production and Management | 2 | 1
Thesis 1 | Major Farm Practice (Outline) | 2 | 0 | noroom
Ag Gen 2 | Agricultural Biotechnology | 2 | 1
Ag Ext 2 | Management of Extension Programs | 3 | 0
## 3 summer
Agri 101 | Apprenticeship/On-the-Job Training (240 hours) | 0 | 6 | noroom
## 4 1st
Sem A | Seminar A | 1 | 0
Thesis 2 | Major Farm Practice (Experimental) | 0 | 2 | noroom
GE Rizal | Life and Works of Rizal | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
## 4 2nd
Thesis 3 | Major Farm Practice (Manuscript and Defense) | 2 | 0 | noroom
Sem B | Seminar B | 1 | 0
Com En | Competency Enhancement | 6 | 0
""")

NEW = ('2025 Curricula', 2026)
NEW_PROGRAMS['BSFI'] = ('Bachelor of Science in Fisheries', 'CAAS')
PREFIX['BSFI'] = 'FI'

# BSFi — CMO 33 s. 2021, effective A.Y. 2026-2027. OJT and the undergraduate thesis need no room.
add('BSFI', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESS 2 | Readings in Philippine History | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
BOT 1 | General and Aquatic Botany | 3 | 2
FISH 111 | Fisheries Laws, Policies and Institutions | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 6 | Art Appreciation | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GESTM 13 | Living in the IT Era | 3 | 0
ZOO 1 | Fundamentals of Zoology | 3 | 2
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESS 8 | Ethics | 3 | 0
GESTM 12 | People and Earth's Ecosystems | 3 | 0
CHEM 11 | Inorganic Analytical Chemistry | 3 | 2
FISH 121 | Ichthyology | 3 | 2
FISHEL 121 | Philippine Fishing Ground | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESTM 11 | Environmental Science | 3 | 0
GESS 12 | Gender and Society | 3 | 0
CHEM 12 | Organic Chemistry | 3 | 2
FISH 122 | Aquatic Ecology and Resources | 3 | 2
FISH 123 | Aquaculture | 3 | 2
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
STAT 11 | Biostatistics | 3 | 0
BIO 23 | Microbiology | 2 | 1
CHEM 33 | Biochemistry | 2 | 1
FISH 131 | Oceanography | 3 | 0
FISH 132 | Fisheries Meteorology | 3 | 0
FISH 133 | Physiology of Aquatic Organisms | 3 | 0
FISH 134 | Aquaculture Engineering | 3 | 0
FISH 135 | Fish Nutrition | 3 | 0
## 3 2nd
FISHEL 133 | Fish Stock Assessment | 3 | 0
FISH 136 | Fish Health Management | 3 | 0
FISH 137 | Post Harvest Fisheries | 3 | 2
FISH 138 | Capture Fisheries | 3 | 2
FISH 139 | Research Design and Methodologies | 2 | 1
FISH 149 | Fish Genetics and Breeding | 2 | 1
## 3 summer
FISH 140 | OJT | 3 | 0 | noroom
## 4 1st
FISHEL 141 | Navigation and Seamanship | 3 | 0
FISH 141 | Project Development and Management | 2 | 1
FISH 142 | Fisheries Management | 3 | 2
FISH 143 | Seminar in Fisheries | 1 | 0
FISH 144 | Undergraduate Thesis | 3 | 0 | noroom
FISH 145 | Coastal Resource Management | 3 | 0
## 4 2nd
FISHEL 134 | Hatchery Management | 2 | 1
FISHEL 142 | Product Development and Value Addition | 2 | 1
FISHEL 150 | Selected Topics in Fisheries | 3 | 0
FISH 146 | Fisheries Entrepreneurship | 3 | 0
FISH 147 | Fishery Product, Safety and Quality | 3 | 0
FISH 148 | Fisheries Extension | 3 | 0
""")
add_old('BSFI', """
## 1 1st
GE PurComm | Purposive Communication | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE Uself | Understanding the Self | 3 | 0
Bot 111 | General and Aquatic Botany | 3 | 2
Fish 111 | Fisheries Laws, Policies and Institutions | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE ArtApp | Art Appreciation | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE LiTE | Living in the IT Era | 3 | 0
GE PEEco | People and Earth's Ecosystems | 3 | 0
Elec 111 | Philippine Fishing Ground | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
Chem 121 | Inorganic Analytical Chemistry | 3 | 2
Zoo 121 | Fundamentals of Zoology | 3 | 2
GE Eth | Ethics | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
Fish 121 | Aquaculture | 3 | 2
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
Chem 122 | Organic Chemistry | 3 | 2
Fish 122 | Aquatic Ecology and Resources | 3 | 2
Fish 123 | Ichthyology | 3 | 2
GE GenSoc | Gender and Society | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
Chem 131 | Biochemistry | 2 | 1
Fish 131 | Oceanography | 3 | 0
Fish 132 | Fisheries Meteorology | 3 | 0
Fish 133 | Physiology of Aquatic Organisms | 3 | 0
Bio 131 | Microbiology | 2 | 1
Fish 134 | Aquaculture Engineering | 3 | 0
Fish 135 | Fish Nutrition | 3 | 0
Elec 132 | Advance Statistics | 3 | 0
## 3 2nd
Fish 136 | Fish Health Management | 3 | 0
Fish 137 | Post Harvest Fisheries | 3 | 2
Fish 138 | Capture Fisheries | 3 | 2
Elec 133 | Fish Stock Assessment | 3 | 0
Elec 134 | Hatchery Management | 2 | 1
Fish 139 | Research Design and Methodologies | 2 | 1
## 3 summer
OJT | On-the-Job Training (240 hours) | 0 | 3 | noroom
## 4 1st
Fish 141 | Project Development and Management | 2 | 1
Elec 141 | Navigation and Seamanship | 3 | 0
Fish 142 | Fisheries Management | 3 | 2
Fish 143 | Seminar in Fisheries | 1 | 0
Fish 144 | Undergraduate Thesis | 3 | 0 | noroom
Fish 145 | Coastal Resource Management | 3 | 0
## 4 2nd
Topic 1 | Selected Topics in Fisheries | 3 | 0
Elec 142 | Product Development and Value Addition | 2 | 1
Fish 146 | Fisheries Entrepreneurship | 3 | 0
Fish 147 | Fishery Product, Safety and Quality | 3 | 0
Fish 148 | Fisheries Extension | 3 | 0
Fish 149 | Fish Genetics and Breeding | 2 | 1
""")

NEW_PROGRAMS['BSAF'] = ('Bachelor of Science in Agroforestry', 'CAAS')
PREFIX['BSAF'] = 'AF'

# BSAF — CMO 9 s. 2006, effective A.Y. 2026-2027. The summer OJT (340 hours) is printed as AFM 109, a code
# already used by Fundamentals of Circular Economy in 3-2; recorded as AFM OJT. OJT and thesis need no room.
add('BSAF', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GESS 12 | Gender and Society | 3 | 0
AFC 100 | Introduction to Agroforestry | 3 | 0
AFM 100 | Community Organizing and Development in Agroforestry | 3 | 0
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
## 1 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
AFC 101 | Agroforestry Nursery Management | 2 | 1
AFM 101 | Diagnosis, Design and Appraisal of Agroforestry System | 2 | 1
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
PATHFit 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESS 8 | Ethics | 3 | 0
ANSCI 100 | Poultry Production | 2 | 1
CRSCI 100 | Field Crops & Spare Cereal Production | 2 | 1
SOIL 100 | Fundamentals of Soils and Soil Fertility | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESS 9 | Life and Works of Rizal | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
ANSCI 101 | Swine Production | 2 | 1
CRSCI 101 | Horticultural Crop Production & Management | 2 | 1
AFC 102 | Agroforestry Taxonomy | 2 | 1
AFC 103 | Applied Plant Physiology for Agroforestry | 2 | 1
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
GESTM 13 | Living in IT Era | 3 | 0
AFC 104 | Fundamentals of Surveying and Mapping | 2 | 1
AFC 105 | Agroforestry Ecology | 2 | 1
AFC 106 | Applied Sociology | 3 | 0
AFC 107 | Integrated Pest Management | 2 | 1
AFM 102 | Statistics and Measurements in Agroforestry | 3 | 0
AFM 103 | Agroforestry Research Methods | 3 | 0
## 3 2nd
AFM 104 | Industrial Agroforestry Project Planning and Management | 3 | 0
AFM 105 | Agroforestry Governance, Policies and Programs | 3 | 0
AFM 106 | Agroforestry Production and Management Systems | 3 | 2
AFM 107 | Soil and Water Conservation | 2 | 1
AFM 108 | Entrepreneurship in Agroforestry | 3 | 2
AFM 109 | Fundamentals of Circular Economy in Agroforestry | 3 | 0
## 3 summer
AFM OJT | On the Job Training (OJT) (340 hours) | 0 | 3 | noroom
## 4 1st
AFM 110 | Agroforestry Extension Models and Approaches | 2 | 1
AFM 111 | Seminar in Agroforestry | 1 | 0
AFM 112 | Fundamentals of Biotechnology | 3 | 0
AFM 113 | Undergraduate Thesis in Agroforestry | 3 | 0 | noroom
AFM 114 | Agro-ecotourism Development & Management | 2 | 1
AFM 115 | Forest Resource Management | 2 | 1
## 4 2nd
AFM 116 | Watershed Management | 2 | 1
AFM 117 | Coastal Agroforestry | 2 | 1
AFM 118 | Forage Establishment and Management | 2 | 1
AFM 119 | Organic Agriculture | 2 | 1
""")
add_old('BSAF', """
## 1 1st
GE Eth | Ethics | 3 | 0
GE GenSoc | Gender and Society | 3 | 0
GE Rizal | Life and Works of Jose Rizal | 3 | 0
GE STS | Science Technology and Society | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Uself | Understanding the Self | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE ArtApp | Art Appreciation | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
IC ELP | English Language Proficiency | 3 | 0
GE Math | Mathematics in Modern World | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE PEEco | People, Earth and the Ecosystem | 3 | 0
AF 100 | Introduction to Agroforestry | 2 | 1
AF 101 | Agroforestry Nursery Management | 2 | 1
AF 102 | Field Crops & Spare Cereal Production | 2 | 1
AF 103 | Poultry Production | 2 | 1
AF 104 | Fundamentals of Soils & Soil Fertility | 2 | 1
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
AF 105 | Soil & Water Conservation | 2 | 1
AF 106 | Agroforestry Ecology | 2 | 1
AF 107 | Agroforestry Taxonomy | 2 | 1
AF 108 | Swine Production | 2 | 1
AF 109 | Statistics and Measurements in Agroforestry | 3 | 0
AF 110 | Horticultural Crop Production & Management | 2 | 1
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
AF 111 | Fundamentals of Surveying and Mapping | 2 | 1
Major Elective 1 | Geo-spatial Method in Agroforestry | 2 | 1
AF 112 | Diagnosis, Design & Appraisal of AF Systems | 2 | 1
AF 113 | Small & Large Ruminant Production | 2 | 1
AF 114 | Industrial Agroforestry Project Planning and Management | 2 | 1
AF 115 | Post Harvest Technology (Primary Crop Processing of Durable & Perishable Crops) | 2 | 1
## 3 2nd
AF 116 | Applied Plant Physiology for Agroforestry | 3 | 0
AF 117 | Agroforestry Research Methods | 2 | 1
AF 118 | Agroforestry Production and Management Systems | 3 | 2
IC Engg | Fundamentals of Irrigation & Drainage | 2 | 1
AF 119 | Agroforestry Resources Economics & Valuation | 2 | 1
AF 120 | Agro-ecotourism Development & Management System | 3 | 0
## 3 summer
AF 28 | On the Job Training (OJT) (340 hours) | 0 | 6 | noroom
## 4 1st
AF 122 | Agroforestry Governance, Policies, Laws and Programs | 3 | 0
AF 123 | Undergraduate Thesis in Agroforestry | 4 | 2 | noroom
AF 124 | Wood Structure and Identification in Agroforestry | 2 | 1
Major Elective 2 | Silvicultural Systems in Agroforestry | 2 | 1
AF 125 | Agroforestry Extension Models & Approaches | 3 | 0
## 4 2nd
AF 126 | Integrated Pest Management (IPM) | 2 | 1
AF 127 | Entrepreneurship in Agroforestry | 3 | 2
AF 128 | Community Organizing & Development in Agroforestry | 2 | 1
AF 129 | Seminar in Agroforestry | 1 | 0
AF 130 | Watershed Management | 2 | 1
Major Elective 3 | Environmental Management System | 3 | 0
""")

NEW_PROGRAMS['BSMB'] = ('Bachelor of Science in Marine Biology', 'CAAS')
PREFIX['BSMB'] = 'MB'

# BSMB — CMO 46 s. 2017, effective A.Y. 2026-2027. 4-2 prints a lec sub-total of 9; the rows add to 12 lec, 3 lab.
# OJT and the three thesis courses (MB 150/160/170) need no room.
add('BSMB', *NEW, OLD22, """
## 1 1st
PHYS 4 | Mechanics, Electromagnetism, and Gravitational Theory | 2 | 1
GESTM 4 | Mathematics in the Modern World | 3 | 0
CHEM 31 | Inorganic Chemistry | 2 | 1
BIO 24 | Cell and Molecular Biology | 2 | 2
GESTM 13 | Living in the IT Era | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
GEAH 6 | Art Appreciation | 3 | 0
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
PHYS 5 | Waves, Optics and Thermodynamics | 2 | 1
MATH 11 | Calculus for Life Sciences | 4 | 0
CHEM 32 | Organic Chemistry | 2 | 2
BIO 21 | General Physiology | 2 | 1
GESS 1 | Understanding the Self | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
MB 121 | Geological and Physical Oceanography | 2 | 2
CHEM 33 | Biochemistry | 2 | 1
BIO 20 | Developmental and Reproductive Biology | 2 | 1
MB 123 | Marine Invertebrates | 2 | 2
STAT 11 | Biostatistics | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
MB 122 | Biological and Chemical Oceanography | 2 | 2
MB 124 | Marine Vertebrates | 2 | 2
BIO 22 | Genetics | 2 | 2
GESS 12 | Gender and Society | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
MBE 132 | Marine Plankton | 2 | 1
MB 131 | Marine Botany | 2 | 2
MB 132 | Elements of Research | 3 | 0
MBE 131 | Marine Pollution | 2 | 1
MB 134 | Marine Microorganisms and Fungi | 2 | 2
## 3 2nd
MB 133 | Marine Ecology | 2 | 2
GESS 3 | The Contemporary World | 3 | 0
MB 150 | Development of Problem, Sampling Design and Methods | 2 | 0 | noroom
MB 141 | Systematics, Biodiversity and Evolution | 2 | 2
GEAH 14 | Indigenous Creative Crafts | 3 | 0
## 3 summer
MB 139 | On-The-Job Training (240 hours) | 0 | 3 | noroom
## 4 1st
MB 142 | Coral Reefs | 2 | 1
GESTM 7 | Science, Technology and Society | 3 | 0
MB 160 | Data Gathering and Data Analysis | 2 | 0 | noroom
GESS 2 | Readings in Philippine History | 3 | 0
BIO 122 | Ecology | 2 | 1
EARTHS 1 | Earth Science | 2 | 1
## 4 2nd
MB 143 | Integrated Coastal/Marine Resources Management | 2 | 2
GESS 9 | The Life and Works of Rizal | 3 | 0
MB 170 | Write-up and Presentation of Results | 2 | 0 | noroom
MBE 133 | Remote Sensing and GIS | 2 | 1
GESS 8 | Ethics | 3 | 0
""")
add_old('BSMB', """
## 1 1st
Physics 1 | Mechanics, Electromagnetism and Gravitational Theory | 2 | 1
GE Math | Mathematics in the Modern World | 3 | 0
Chem 1 | Inorganic Chemistry | 2 | 1
Bio 1 | Cell and Molecular Biology | 2 | 2
GE LiTE | Living in the IT Era | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
Physics 2 | Waves, Optics and Thermodynamics | 2 | 1
Math 1 | Calculus (Integrative) | 4 | 0
Chem 2 | Organic Chemistry | 2 | 2
Bio 2 | General Physiology | 2 | 1
GE USelf | Understanding the Self | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
MB 1 | Geological and Physical Oceanography | 2 | 2
Chem 3 | Biochemistry | 2 | 1
Bio 3 | Developmental and Reproductive Biology | 2 | 1
GE ArtApp | Art Appreciation | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
Math 2 | Inferential Statistics and Biometry | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
MB 2 | Biological and Chemical Oceanography | 2 | 2
MB 3 | Marine Invertebrates | 2 | 2
Bio 4 | Ecology | 2 | 1
GE SocSciPhi | Social Sciences and Philosophy | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
MB 4 | Marine Vertebrates | 2 | 2
MB 5 | Marine Botany | 2 | 2
Bio 5 | Genetics | 2 | 2
MB 6 | Elements of Research | 3 | 0
Elec MB 1 | Mariculture and Silviculture | 2 | 1
GE Ethics | Ethics | 3 | 0
## 3 2nd
MB 7 | Marine Ecology | 2 | 2
ES 1 | Earth Science | 2 | 1
GE ConWorld | The Contemporary World | 3 | 0
GE ArtHum | Arts and Humanities | 3 | 0
Elec MB 2 | Marine Plankton | 2 | 1
Thesis 1 | Development of Problem, Sampling Design and Methods | 2 | 0 | noroom
## 3 summer
Practicum | Practicum (144 hours) | 0 | 3 | noroom
## 4 1st
MB 8 | Coral Reefs | 2 | 1
MB 9 | Marine Microorganisms and Fungi | 2 | 2
GE STS | Science, Technology and Society | 3 | 0
Elec MB 3 | Marine Natural Products | 2 | 1
Thesis 2 | Data Gathering and Data Analysis | 2 | 0 | noroom
## 4 2nd
MB 10 | Integrated Coastal/Marine Resources Management | 2 | 2
MB 11 | Systematics, Biodiversity and Evolution | 2 | 2
GE Rizal | The Life and Works of Rizal | 3 | 0
Thesis 3 | Write-up and Presentation of Results | 2 | 0 | noroom
""")
