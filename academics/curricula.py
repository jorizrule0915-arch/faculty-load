"""Curricula transcribed from the CHED-noted prospectuses (SNSU Curriculum Development Office links).

CURRICULA[program_code] = {'label', 'effective_year', 'old': (label, effective_year) for courses already in the
system that belong to the previous curriculum, 'courses': {(year, sem): [(code, title, lec_units, lab_units, opts)]}}.
Hours: 1 lecture unit = 1 hour, 1 lab unit = 3 hours. opts: 'noroom' (NSTP / PATHFIT / OJT, printed TBA).
"""

COG = ('2', '1')  # cognate / track courses: 2 lec + 1 lab units

CURRICULA = {
    'BSCPE': {
        'label': '2025 Curricula',
        'effective_year': 2026,  # "Effective: AY 2026-2027", CMO 87 s. 2017
        'old': ('2022 Curricula', 2022),
        'courses': {
            (1, '1st'): [
                ('GESTM 4', 'Mathematics in the Modern World', 3, 0),
                ('GESTM 7', 'Science, Technology, and Society', 3, 0),
                ('MATH 1', 'Foundational Course in Mathematics', 3, 0),
                ('CHEM 3', 'Chemistry for Engineers', 3, 1),
                ('CpE 101', 'Computer Engineering as a Discipline', 2, 0),
                ('CpE 102', 'Programming Logic and Design', 0, 2),
                ('PATHFIT 1', 'Movement Competency Training (MCT)', 2, 0, 'noroom'),
                ('NSTP 1', 'National Service Training Program 1', 3, 0, 'noroom'),
            ],
            (1, '2nd'): [
                ('GESS 1', 'Understanding the Self', 3, 0),
                ('GEAH 5', 'Purposive Communication', 3, 0),
                ('MATH 21', 'Calculus 1', 4, 0),
                ('PHYS 3', 'Physics for Engineers', 3, 1),
                ('CpE 103', 'Data Structures and Algorithms', 0, 2),
                ('CpE 104', 'Discrete Mathematics', 3, 0),
                ('PATHFIT 2', 'Exercise-based Fitness Activities', 2, 0, 'noroom'),
                ('NSTP 2', 'National Service Training Program 2', 3, 0, 'noroom'),
            ],
            (2, '1st'): [
                ('GEAH 6', 'Art Appreciation', 3, 0),
                ('MATH 22', 'Calculus 2', 4, 0),
                ('MATH 30', 'Engineering Data Analysis', 3, 0),
                ('ES 2', 'Computer-Aided Drafting', 0, 1),
                ('ES 5', 'Engineering Economics', 3, 0),
                ('EE 100', 'Fundamentals of Electrical Circuits', 3, 1),
                ('CpE 105', 'Object Oriented Programming', 0, 2),
                ('PATHFIT 3', 'Choice of Dance Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities', 2, 0, 'noroom'),
            ],
            (2, '2nd'): [
                ('GESS 3', 'The Contemporary World', 3, 0),
                ('GESS 12', 'Gender and Society', 3, 0),
                ('MATH 40', 'Differential Equations', 3, 0),
                ('ECE 102b', 'Fundamentals of Electronic Circuits', 3, 1),
                ('CpE 106', 'Numerical Methods', 2, 1),
                ('CpE 107', 'Software Design', 3, 1),
                ('CpE 108', 'Database Management System', 2, 1),
                ('PATHFIT 4', 'Choice of Dance Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities', 2, 0, 'noroom'),
            ],
            (3, '1st'): [
                ('GESS 8', 'Ethics', 3, 0),
                ('GESS 9', 'Life and Works of Rizal', 3, 0),
                ('CpE 109', 'Feedback and Control Systems', 3, 0),
                ('CpE 110', 'Logic Circuits and Design', 3, 1),
                ('CpE 111', 'Operating Systems', 3, 0),
                ('CpE 112', 'Data and Digital Communications', 3, 0),
                ('CpE 113', 'Computer Engineering Drafting and Design', 0, 1),
                ('CpE 114', 'Fundamentals of Mixed Signals and Sensors', 3, 0),
            ],
            (3, '2nd'): [
                ('GESS 2', 'Readings in Philippine History', 3, 0),
                ('CpE 115', 'Computer Networks and Security', 3, 1),
                ('CpE 116', 'Microprocessors', 3, 1),
                ('CpE 117', 'Emerging Technologies 1 in CpE - Big Data Analytics', 0, 1),
                ('CpE 118', 'Introduction to HDL', 0, 1),
                ('CpE 119', 'Research Methods', 0, 1),
                ('CpE 120', 'Basic Occupational Safety and Health', 3, 0),
                ('CpE 150', 'Track 2 (Data Science): Computational Thinking with Python', *COG),
            ],
            (3, 'summer'): [
                ('CpE 121', 'On-the-Job Training (240 Hours)', 3, 0, 'noroom'),
            ],
            (4, '1st'): [
                ('GESTM 12', "People and the Earth's Ecosystem", 3, 0),
                ('CpE 122', 'Embedded Systems', 3, 1),
                ('CpE 123', 'Emerging Technologies 2 in CpE - Computer Vision', 0, 1),
                ('CpE 124', 'CpE Project Design 1', 0, 2),
                ('CpE 125', 'Digital Signal Processing and Application', 3, 1),
                ('CpE 126', 'Computer Architecture and Organization', 3, 1),
                ('CpE 151', 'Track 2 (Data Science): Predictive Analytics using Machine Learning', *COG),
            ],
            (4, '2nd'): [
                ('GEAH 12', 'Philippine Popular Culture', 3, 0),
                ('ES 8', 'Technopreneurship', 3, 0),
                ('CpE 127', 'CpE Laws and Professional Practice', 2, 0),
                ('CpE 128', 'Emerging Technologies 3 in CpE - Mobile App Development', 0, 1),
                ('CpE 129', 'Seminars and Field Trips', 0, 1),
                ('CpE 130', 'CpE Practice and Design 2', 0, 1),
                ('CpE 152', 'Track 2 (Data Science): Advanced Machine Learning and Deep Learning', *COG),
            ],
        },
    },
}


def _parse(text):
    """'## 1 1st' starts a semester; then 'CODE | Title | lec | lab [| noroom]' per line."""
    out, key = {}, None
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith('##'):
            y, sem = line[2:].split()
            key = (int(y), sem)
            out[key] = []
            continue
        parts = [p.strip() for p in line.split('|')]
        out[key].append((parts[0], parts[1], parts[2], parts[3], *parts[4:]))
    return out


def add(code, label, year, old, text):
    CURRICULA[code] = {'label': label, 'effective_year': year, 'old': old, 'courses': _parse(text)}


# BSCE — CMO 92 s. 2017, effective A.Y. 2026-2027. Professional courses: Structural Engineering track.
add('BSCE', '2025 Curricula', 2026, ('2022 Curricula', 2022), """
## 1 1st
GESS 2 | Readings in Philippine History | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
MATH 1 | Foundational Course in Mathematics | 3 | 0
CHEM 3 | Chemistry for Engineers | 3 | 1
CE 100 | Civil Engineering Orientation | 2 | 0
PATHFIT 1 | Physical Fitness and Health | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 1 | Understanding the Self | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GEAH 12 | Philippine Popular Culture | 3 | 0
MATH 21 | Calculus 1 | 4 | 0
ES 1 | Engineering Drawing and Plans | 0 | 1
PATHFIT 2 | Rhythmic Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 6 | Art Appreciation | 3 | 0
GESS 8 | Ethics | 3 | 0
MATH 22 | Calculus 2 | 4 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
PHYS 3 | Physics for Engineers | 3 | 1
ES 5 | Engineering Economics | 3 | 0
CE 101 | Geology for Civil Engineers | 2 | 0
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESTM 12 | People and the Earth's Ecosystem | 3 | 0
GESS 12 | Gender and Society | 3 | 0
MATH 40 | Differential Equations | 3 | 0
CPE 100 | Computer Fundamentals and Programming | 0 | 2
ES 10 | Statics of Rigid Bodies | 3 | 0
CE 102 | Engineering Utilities (Basic EE) | 3 | 0
CE 103 | Engineering Utilities (Basic ME) | 3 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
MATH 50 | Numerical Solutions to CE Problems | 2 | 1
ES 2 | Computer-Aided Drafting | 0 | 1
ES 7 | Engineering Management | 3 | 0
ES 11 | Dynamics of Rigid Bodies | 2 | 0
ES 12 | Mechanics of Deformable Bodies | 3 | 1
CE 104 | Construction Occupational Safety and Health (COSH) | 3 | 0
CE 105 | Fundamentals of Surveying | 2 | 2
## 3 2nd
CE 106 | Structural Theory | 3 | 1
CE 107 | Hydraulics | 4 | 1
CE 108 | Highway and Railroad Engineering | 3 | 0
CE 109 | Construction Materials & Testing | 2 | 1
CE 110 | Building Systems Design | 2 | 1
CE 111 | Quantity Surveying | 1 | 1
CE 112 | Methods of Research | 0 | 1
CE 113 | CE Seminars and Field Trips | 0 | 1
## 3 summer
CE 114 | On-the-Job Training (240 Hours) | 3 | 0 | noroom
## 4 1st
ES 8 | Technopreneurship | 3 | 0
CE 115 | Principles of Steel Design | 2 | 1
CE 116 | Principles of Reinforced/Prestressed Concrete | 3 | 1
CE 117 | Geotechnical Engineering 1 (Soil Mechanics) | 3 | 1
CE 118 | CE Project 1 | 1 | 2
CE 119 | Principles of Transportation Engineering | 3 | 0
CE 120 | Hydrology | 3 | 0
CES 125 | PC 1: Earthquake Engineering | 3 | 0
## 4 2nd
CE 121 | Construction Methods and Project Management | 3 | 0
CE 122 | CE Correlation Course | 0 | 3
CE 123 | CE Law, Ethics and Contracts | 2 | 0
CE 124 | CE Project 2 | 1 | 1
CES 126 | PC 2: Bridge Engineering | 3 | 0
CES 127 | PC 3: Computer Softwares in Structural Analysis | 1 | 2
CES 128 | PC 4: Design of Steel Structures | 3 | 0
CES 129 | PC 5: Foundation and Retaining Wall Design | 3 | 0
""")

# BSEE — CMO 88 s. 2017, effective A.Y. 2026-2027.
add('BSEE', '2025 Curricula', 2026, ('2022 Curricula', 2022), """
## 1 1st
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GEAH 12 | Philippine Popular Culture | 3 | 0
MATH 1 | Foundational Course in Mathematics | 3 | 0
CHEM 3 | Chemistry for Engineers | 3 | 1
ES 2 | Computer-aided Drafting | 0 | 1
CPE 100 | Computer Programming | 0 | 2
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 1 | Understanding the Self | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESS 12 | Gender and Society | 3 | 0
MATH 21 | Calculus 1 | 4 | 0
PHYS 3 | Physics for Engineers | 3 | 1
ES 3 | Environmental Science and Engineering | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 6 | Art Appreciation | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
MATH 22 | Calculus 2 | 4 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
PHYS 21 | Basic Thermodynamics | 2 | 0
ES 4 | Engineering Mechanics | 3 | 0
EE 101 | Electrical Circuits 1 | 3 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 8 | Ethics | 3 | 0
GESTM 12 | People and the Earth's Ecosystem | 3 | 0
MATH 40 | Differential Equations | 3 | 0
PHYS 22 | Fluid Mechanics | 2 | 0
ES 5 | Engineering Economics | 3 | 0
ES 9 | Fundamentals of Deformable Bodies | 2 | 0
ECE 100b | Electronic Circuits: Devices and Analysis | 3 | 1
EE 102 | Electrical Circuits 2 | 3 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ECE 101b | Logic Circuits and Switching Theory | 2 | 0
ECE 102c | Fundamentals of Electronic Communications | 3 | 0
ECE 103b | Electromagnetics | 3 | 0
ECE 123 | Industrial Electronics | 3 | 1
EE 103 | Engineering Mathematics for EE | 3 | 0
EE 104 | Electrical Machines 1 | 1 | 1
EE 105 | Electrical Apparatus and Devices | 2 | 1
EE 106 | EE Law, Codes, and Professional Ethics | 2 | 0
## 3 2nd
GESTM 7 | Science, Technology and Society | 3 | 0
CPE 116b | Microprocessor Systems | 2 | 0
CPE 120b | Basic Occupational Safety and Health | 3 | 0
EE 107 | Numerical Methods and Analysis | 2 | 1
EE 108 | Electrical Machines 2 | 3 | 1
EE 109 | Research Methods | 0 | 1
EE 110 | Feedback and Control Systems | 2 | 0
EE 111 | Seminars/Colloquia & Field Trips | 0 | 1
ICEE 1 | EE Competency Enhancement 1 (Mathematical Foundations for Sustainable Energy Systems) | 0 | 1
## 3 summer
EE 112 | On-the-Job Training (240 Hours) | 3 | 0 | noroom
## 4 1st
ES 6 | Materials Science and Engineering | 3 | 0
EE 113 | Electrical Standards and Practices | 0 | 1
EE 114 | Electrical Systems and Illumination Engineering Design | 3 | 2
EE 115 | Professional Elective 1 (Power Systems Protection) | 3 | 0
EE 116 | Management of Engineering Projects | 2 | 0
EE 117 | Research Project or Capstone Design Project 1 for EE | 0 | 2
EE 118 | Instrumentation and Control | 2 | 1
ICEE 2 | EE Competency Enhancement 2 (Engineering Sciences and Energy Systems) | 0 | 1
## 4 2nd
GESS 2 | Readings in Philippine History | 3 | 0
ES 8 | Technopreneurship | 3 | 0
EE 119 | Power Systems Analysis | 3 | 1
EE 120 | Fundamentals of Power Plant Engineering Design | 0 | 1
EE 121 | Distribution Systems and Substation Design | 2 | 1
EE 122 | Professional Elective 2 (Electrical Audit Evaluation) | 3 | 0
EE 123 | Research Project or Capstone Design Project 2 for EE | 0 | 1
ICEE 3 | EE Competency Enhancement 3 (Advanced Electrical Engineering and Sustainable Power Systems) | 0 | 1
""")

# BSECE — CMO 101 s. 2017, effective A.Y. 2026-2027.
add('BSECE', '2025 Curricula', 2026, ('2022 Curricula', 2022), """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESS 2 | Readings in Philippine History | 3 | 0
MATH 1 | Foundational Course in Mathematics | 3 | 0
CHEM 3 | Chemistry for Engineers | 3 | 1
ES 2 | Computer Aided Drafting | 0 | 1
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 3 | The Contemporary World | 3 | 0
GESTM 12 | People and the Earth's Ecosystem | 3 | 0
PHYS 3 | Physics for Engineers | 3 | 1
MATH 21 | Calculus 1 | 4 | 0
ES 6 | Material Science and Engineering | 3 | 0
CpE 100 | Computer Programming | 0 | 2
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ES 3 | Environmental Science and Engineering | 3 | 0
MATH 22 | Calculus 2 | 4 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
PHYS 20 | Physics 2 | 3 | 1
ECE 100 | Electronics 1: Electronics Devices and Circuits | 3 | 1
EE 101 | Circuits 1 | 3 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GEAH 5 | Purposive Communication | 3 | 0
MATH 40 | Differential Equations | 2 | 1
EE 102 | Circuits 2 | 3 | 1
ECE 101 | Digital Electronics 1: Logic Circuits and Switching | 3 | 1
ECE 102 | Electronics 2: Electronics Circuit Analysis and Design | 3 | 1
ECE 103 | Electromagnetics | 3 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 8 | Ethics | 3 | 0
ECE 109 | Seminars/Field Trips/Colloquium | 0 | 1
ECE 104 | Advanced Engineering Mathematics for ECE | 3 | 1
ECE 105 | Electronics 3: Electronics Systems and Design | 3 | 1
ECE 106 | Communications 1: Principles of Communication | 3 | 1
ECE 107 | ECE Elective 1: Analog and Digital IC Design | 3 | 0
ECE 108 | ECE Elective 2: Advanced Networking | 3 | 0
## 3 2nd
ECE 110 | Digital Electronics 2: Microprocessor, Microcontroller | 3 | 1
ECE 111 | Communications 2: Modulation and Coding | 3 | 1
ECE 112 | Feedback and Control Systems | 3 | 1
ECE 113 | Signals, Spectra, Signal Processing | 3 | 1
ECE 114 | Methods for Research | 3 | 0
ECE 115 | ECE Elective 3: ICT Infrastructure | 3 | 0
ECE 116 | ECE Elective 4: Electronics Ancillary Systems | 3 | 0
## 3 summer
ECE 117 | On-the-Job Training (240 hrs) | 3 | 0 | noroom
## 4 1st
GESS 9 | Life and Works of Rizal | 3 | 0
ES 5 | Engineering Economics | 3 | 0
ES 8 | Technopreneurship | 3 | 0
ECE 118 | Communications 3: Data Communications | 3 | 1
ECE 119 | Communications 4: Transmission Media and Antenna Systems and Designs | 3 | 1
ECE 120 | Design 1/Capstone Project 1 | 0 | 2
ICECE 1 | Electronics Engineering Enhancement 1 | 0 | 1
## 4 2nd
GESTM 7 | Science, Technology, and Society | 3 | 0
GEAH 12 | Philippine Popular Culture | 3 | 0
GESS 12 | Gender and Society | 3 | 0
ES 7 | Engineering Management | 3 | 0
ECE 121 | ECE Laws, Contracts, Ethics, Standards & Safety | 3 | 0
ECE 122 | Design 2/Capstone Project 2 | 0 | 1
ICECE 2 | Electronics Engineering Enhancement 2 | 0 | 1
""")

# BET programs — CMO 20 s. 2025, effective A.Y. 2026-2027. They replace BAET / BEET / BEXET / BMET.
# RENAMED[old code] = (new code, new name): the old program keeps its faculty and older batches.
PREFIX = {'BET-MET-AT': 'METAT', 'BET-EET': 'EET', 'BET-ECT': 'ECT', 'BET-MET-MT': 'METMT',
          'BET-MET-ART': 'METART', 'BET-MET-WAFT': 'METWAFT'}
RENAMED = {
    'BAET': ('BET-MET-AT', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, '
                           'Track: Automotive Technology'),
    'BEET': ('BET-EET', 'Bachelor of Engineering Technology major in Electrical Technology'),
    'BEXET': ('BET-ECT', 'Bachelor of Engineering Technology major in Electronics Technology'),
    'BMET': ('BET-MET-MT', 'Bachelor of Engineering Technology major in Mechanical Engineering Technology, '
                           'Track: Mechanical Technology'),
}
NEW_COLLEGES = {}  # code: name — colleges load_curriculum creates if missing
NEW_PROGRAMS = {  # code: (name, college)
    'BET-MET-ART': ('Bachelor of Engineering Technology major in Mechanical Engineering Technology, '
                    'Track: Air-conditioning and Refrigeration Technology', 'COE'),
    'BET-MET-WAFT': ('Bachelor of Engineering Technology major in Mechanical Engineering Technology, '
                     'Track: Welding and Fabrication Technology', 'COE'),
}

add('BET-MET-AT', '2025 Curricula', 2026, ('2022 Curricula', 2022), """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
CHEM 3a | Chemistry for Engineering Technology | 3 | 0
PHYS 3a | Physics for Engineering Technology | 3 | 1
MATH 1 | Foundational Course in Mathematics | 3 | 0
ES 1 | Engineering Drawing & Plans | 0 | 1
MET 100 | Orientation to BET | 3 | 0
PATHFIT 1 | Movement Competency Training (MCT) | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
MATH 21 | Calculus 1 | 3 | 0
ES 2 | Computer Aided Drafting (CAD) | 0 | 1
ES 10 | Statics of Rigid Bodies | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
MATH 22 | Calculus 2 | 3 | 0
ES 11 | Dynamics of Rigid Bodies | 2 | 0
ES 12 | Mechanics of Deformable Bodies | 3 | 0
BET 100 | Basic Electrical Engineering | 2 | 1
AT 100 | Automotive Engineering System | 3 | 0
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 8 | Ethics | 3 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
BET 101 | Basic Electronics | 2 | 1
MET 101 | Material Science and Engineering | 2 | 1
MET 102 | Thermodynamics | 3 | 0
MET 103 | Metrology | 3 | 0
AT 101 | Internal Combustion Engine | 3 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESTM 7 | Science, Technology & Society | 3 | 0
CPE 100 | Computer Programming | 0 | 1
MET 104 | Machine Tools and Processes 1 | 3 | 1
MET 105 | Quality Control and Inspection System | 3 | 0
MET 106 | Basic Occupational Safety and Health | 3 | 0
MET 107 | Fluid Mechanics | 3 | 0
MET 108 | Welding Process | 2 | 1
MET 109 | Computer-Aided Manufacturing (CAD-CAM) | 0 | 1
AT 102 | Automotive Materials and Manufacture | 2 | 0
## 3 2nd
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 12 | Gender & Society | 3 | 0
GESS 15 | Labor Education | 3 | 0
ES 5 | Engineering Economics | 3 | 0
EE 124 | DC and AC Machinery | 2 | 1
MET 110 | Project Development 1 | 1 | 1
MET 111 | Technology Ethics, Technical Codes and Standards | 2 | 0
AT 103 | Automotive EE/ECE Instrumentation and Control | 2 | 1
## 4 1st
GESS 11 | The Entrepreneurial Mind | 3 | 0
ES 3 | GEC Free Elective - Environmental Science | 3 | 0
ES 8 | Technopreneurship | 3 | 0
MET 112 | Project Development 2 | 0 | 2
AT 104 | Automotive Electronics and Electricity | 2 | 0
AT 105 | Automotive Fuel and Emission | 2 | 1
AT 106 | Driving (Light Vehicle) | 1 | 1
AT 107 | Heavy Equipment Fundamentals | 1 | 1
AT 108 | Garage Supervision | 1 | 0
## 4 2nd
MET 113 | On-the-Job Training (720 Hours) | 6 | 0 | noroom
""")

add('BET-EET', '2025 Curricula', 2026, ('2022 Curricula', 2022), """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
MATH 1 | Foundational Course in Mathematics | 3 | 0
MATH 21 | Calculus 1 | 4 | 0
PHYS 3a | Physics for Engineering Technologists | 3 | 1
EET 100 | BET Orientation | 3 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
MATH 22 | Calculus 2 | 4 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
CHEM 3a | Chemistry for Engineering Technologists | 3 | 1
ES 4 | Engineering Mechanics | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESTM 7 | Science, Technology, and Society | 3 | 0
GESS 12 | Gender and Society | 3 | 0
PHYS 21 | Basic Thermodynamics | 2 | 0
ES 12a | Mechanics of Deformable Bodies | 2 | 0
ECE 100b | Electronic Circuits, Devices and Analysis | 3 | 1
ECE 123 | Industrial Electronics | 3 | 1
EET 101 | Electrical Circuits 1 | 3 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 8 | Ethics | 3 | 0
PHYS 22 | Fluid Mechanics | 2 | 0
ES 2 | Computer-Aided Drafting | 0 | 1
ES 6 | Material Science and Engineering | 3 | 0
CPE 120a | Basic Occupational Safety and Health | 3 | 0
ECE 101c | Logic Circuits and Switching Theory | 1 | 1
ECE 102c | Fundamentals Principle of Communications | 3 | 0
EET 102 | Electrical Circuits 2 | 3 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 9 | Life and Works of Rizal | 3 | 0
ES 5 | Engineering Economics | 3 | 0
CPE 100 | Computer Programming | 0 | 2
CPE 116c | Microprocessor Systems | 1 | 1
EET 103 | EE Law, Codes, Standards and Ethics | 2 | 0
EET 104 | Electrical Machines and Control | 3 | 1
EET 105 | Programmable Logic Controller | 2 | 1
## 3 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESS 15 | Labor Education | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
EET 106 | Electrical Wiring System | 3 | 1
EET 107 | Principle of Power Generation, Transmission and Distribution | 3 | 0
EET 108 | Project Development 1 with IPR | 2 | 1
EET 109 | Elective 1 (Intelligent Electrical Systems) | 3 | 0
## 4 1st
ES 8 | Technopreneurship | 3 | 0
EET 110 | Elective 2 (Applied Renewable Energy Systems) | 3 | 0
EET 111 | Project Development 2 with IPR | 0 | 2
EET 112 | Auxiliary Electrical Services | 2 | 1
EET 113 | Electro Transport Technology | 2 | 0
EET 114 | Electrical Control and Automation | 3 | 1
## 4 2nd
EET 115 | On-the-Job Training (720 Hours) | 6 | 0 | noroom
""")

add('BET-ECT', '2025 Curricula', 2026, ('2022 Curricula', 2022), """
## 1 1st
GEAH 5 | Purposive Communication | 3 | 0
CHEM 3a | Chemistry for Engineering Technology | 3 | 1
PHYS 3a | Physics for Engineering Technology | 3 | 1
MATH 1 | Foundational Course in Mathematics | 3 | 0
MATH 21 | Calculus 1 | 4 | 0
ECT 100 | Orientation BET | 3 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 1 | Understanding the Self | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
ES 2 | Computer-aided Drafting | 0 | 1
ES 6 | Materials Science and Engineering | 3 | 0
PHYS 20 | Physics 2 | 3 | 1
MATH 22 | Calculus 2 | 4 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 6 | Art Appreciation | 3 | 0
GESTM 7 | Science, Technology, and Society | 3 | 0
GESS 12 | Gender and Society | 3 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
CPE 100 | Computer Programming | 0 | 2
EET 101 | Electrical Circuits 1 | 3 | 1
ECT 101 | Electronics Devices and Circuits | 3 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESS 8 | Ethics | 3 | 0
EET 102 | Electrical Circuits 2 | 3 | 1
ECT 102 | Electronics Circuit, Devices and Application | 3 | 1
ECT 103 | Principles of Communications | 3 | 1
ECT 104 | Logic Circuits and Switching Theory | 3 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 9 | Life and Works of Rizal | 3 | 0
ES 2A | Computer Engineering Drafting and Design | 0 | 1
CPE 120a | Basic Occupational Health and Safety | 3 | 0
ECT 105 | Electronics System and Application | 3 | 1
ECT 106 | Feedback and Control System | 3 | 1
ECT 107 | ECE Laws, Contracts, Ethics, and Standards | 3 | 0
ECT 108 | ECET Elective 1 - Pneumatics, Electropneumatics & PLC | 3 | 1
## 3 2nd
GESS 15 | Labor Education | 3 | 0
ES 5 | Engineering Economics | 3 | 0
ECT 109 | ECET Elective 2: Human-centered Industrial Electronics | 3 | 0
ECT 110 | ECET Elective 3: Advanced Industrial Electronics and Smart Manufacturing | 3 | 0
ECT 111 | Microprocessor and Microcontroller Systems | 3 | 1
ECT 112 | Project Development 1 with IPR | 2 | 1
## 4 1st
GESTM 11 | Environmental Science | 3 | 0
ES 7 | Engineering Management | 3 | 0
ES 8 | Technopreneurship | 3 | 0
ECT 113 | ECET Elective 4 - Advanced Satellite Communication | 3 | 0
ECT 114 | Project Development 2 | 0 | 2
## 4 2nd
ECT 115 | On-the-Job Training (720 Hours) | 6 | 0 | noroom
""")


# BET-MET tracks share one core; each track adds its own courses (MT / ART / WAFT).
MET_CORE = """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
CHEM 3a | Chemistry for Engineering Technology | 3 | 1
PHYS 3a | Physics for Engineering Technology | 3 | 1
MATH 1 | Foundational Course in Mathematics | 3 | 0
ES 1 | Engineering Drawing & Plans | 0 | 1
MET 100 | Orientation to BET | 3 | 0
PATHFIT 1 | Movement Competency Training (MCT) | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
MATH 21 | Calculus 1 | 3 | 0
ES 2 | Computer-Aided Drafting (CAD) | 0 | 1
ES 10 | Statics of Rigid Bodies | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
MATH 22 | Calculus 2 | 3 | 0
ES 11 | Dynamics of Rigid Bodies | 2 | 0
ES 12 | Mechanics of Deformable Bodies | 3 | 0
BET 100 | Basic Electrical Engineering | 2 | 1
{2-1}
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 8 | Ethics | 3 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
BET 101 | Basic Electronics | 2 | 1
MET 101 | Material Science and Engineering | 2 | 1
MET 102 | Thermodynamics | 3 | 0
MET 103 | Metrology | 3 | 0
{2-2}
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESTM 7 | Science, Technology & Society | 3 | 0
CPE 100 | Computer Programming | 0 | 1
MET 104 | Machine Tools and Processes 1 | 3 | 1
MET 105 | Quality Control and Inspection System | 3 | 0
MET 106 | Basic Occupational Safety and Health | 3 | 0
MET 107 | Fluid Mechanics | 3 | 0
MET 108 | Welding Process | 2 | 1
MET 109 | Computer-Aided Manufacturing (CAD-CAM) | 0 | 1
{3-1}
## 3 2nd
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 12 | Gender & Society | 3 | 0
GESS 15 | Labor Education | 3 | 0
ES 5 | Engineering Economics | 3 | 0
EE 124 | DC and AC Machinery | 2 | 1
MET 110 | Project Development 1 | 1 | 1
MET 111 | Technology Ethics, Technical Codes and Standards | 2 | 0
{3-2}
## 4 1st
GESS 11 | The Entrepreneurial Mind | 3 | 0
ES 3 | GEC Free Elective - Environmental Science | 3 | 0
ES 8 | Technopreneurship | 3 | 0
MET 112 | Project Development 2 | 0 | 2
{4-1}
## 4 2nd
MET 113 | On-the-Job Training (720 Hours) | 6 | 0 | noroom
"""


def met_track(code, track):
    text = MET_CORE
    for key, rows in track.items():
        text = text.replace('{' + key + '}', rows.strip())
    add(code, '2025 Curricula', 2026, ('2022 Curricula', 2022), text)


met_track('BET-MET-MT', {
    '2-1': 'MT 100 | Pneumatic and Hydraulics | 2 | 1',
    '2-2': 'MT 101 | Planning and Costing for Manufacture | 2 | 0',
    '3-1': 'MT 102 | Machine Tools and Processes 2 | 1 | 2',
    '3-2': 'MT 103 | CNC Programming and Operations | 2 | 1',
    '4-1': """MT 104 | Jigs and Fixtures | 2 | 1
MT 105 | Manufacturing Processes | 3 | 0
MT 106 | Tool and Die Design Application | 2 | 1""",
})

add('BET-MET-ART', '2025 Curricula', 2026, ('2022 Curricula', 2022), """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
CHEM 3a | Chemistry for Engineering Technologists | 3 | 1
PHYS 3a | Physics for Engineering Technologists | 3 | 1
MATH 1 | Foundational Course in Mathematics | 3 | 0
ES 1 | Engineering Drawing & Plans | 0 | 1
MET 100 | Orientation to BET | 3 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
MATH 21 | Calculus 1 | 3 | 0
ES 2 | Computer Aided Drafting (CAD) | 0 | 1
ES 10 | Statics of Rigid Bodies | 3 | 0
ART 100 | HVACR Code & Standards | 2 | 1
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
MATH 22 | Calculus 2 | 3 | 0
ES 11 | Dynamics of Rigid Bodies | 2 | 0
BET 100 | Basic Electrical Engineering | 2 | 1
ART 101 | Refrigeration Fundamentals & Application | 3 | 1
ART 102 | Workshop Practice 1 | 0 | 2
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 8 | Ethics | 3 | 0
MATH 30 | Engineering Data Analysis | 3 | 0
ES 12 | Mechanics of Deformable Bodies | 3 | 0
BET 101 | Basic Electronics | 2 | 1
MET 101 | Materials Science and Engineering | 2 | 1
MET 102 | Thermodynamics | 3 | 0
MET 103 | Metrology | 3 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESTM 7 | Science, Technology and Society | 3 | 0
MET 104 | Machine Tools and Processes 1 | 3 | 1
MET 105 | Quality Control and Inspection System | 3 | 0
MET 106 | Basic Occupational Safety and Health | 3 | 0
MET 107 | Fluid Mechanics | 3 | 0
MET 108 | Welding Process | 2 | 1
MET 109 | Computer-Aided Manufacturing (CAD-CAM) | 0 | 1
ART 103 | Air-Conditioning Fundamentals & Application | 2 | 1
ART 104 | Workshop Practice 2 | 0 | 2
## 3 2nd
GESS 9 | Life and Works of Rizal | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
GESS 12 | Gender and Society | 3 | 0
ES 5 | Engineering Economics | 3 | 0
EE 124 | DC and AC Machinery | 2 | 1
CPE 100 | Computer Programming | 0 | 1
MET 110 | Project Development 1 | 1 | 1
MET 111 | Technology Ethics, Technical Codes and Standards | 2 | 0
ART 105 | Hydraulics | 3 | 0
## 4 1st
GESS 15 | Labor Education | 3 | 0
ES 8 | Technopreneurship | 3 | 0
MET 112 | Project Development 2 | 0 | 2
ART 106 | Pneumatics/Electro Pneumatics, Hydraulics, and Controls | 3 | 0
ART 107 | Applied Fluid Mechanics | 2 | 0
ART 108 | Heat Transfer | 2 | 0
ART 109 | Instrumentation & Control System | 2 | 1
ART 110 | Special RAC Systems and Heat Load Calculation | 2 | 1
## 4 2nd
MET 113 | On-the-Job Training (720 Hours) | 6 | 0 | noroom
""")

met_track('BET-MET-WAFT', {  # WF 100 / WF 101 titles are cut off in the scan
    '2-1': 'WF 100 | Welding Fundamentals, Safety & Oxy-Acetylene Welding | 2 | 1',
    '2-2': 'WF 101 | Shielded Metal Arc Welding (SMAW) | 3 | 1',
    '3-1': 'WF 102 | Gas Metal Arc Welding (GMAW) & Flux Cored Arc Welding (FCAW) | 3 | 1',
    '3-2': 'WF 103 | Gas Tungsten Arc Welding (GTAW) Technology | 3 | 1',
    '4-1': """WF 104 | Welding Metallurgy & Heat Treatment | 2 | 0
WF 105 | Fabrication Design & Welding Code | 3 | 1
WF 106 | Advanced & High-Energy Welding Processes (Laser & Plasma) | 2 | 1
WF 107 | Welding Inspection, Quality Assurance & Industrial Management | 3 | 0""",
})


# --------------------------------------------------------------------------- old curricula (2022)
# From the old prospectuses (Surigao State College of Technology, CMO 2017, effective A.Y. 2022-2023).
# Codes are the first code printed; the one in brackets is the older code.
OLD = {}


def add_old(code, text):
    OLD[code] = _parse(text)


add_old('BSEE', """
## 1 1st
MATH 110 | Basic Engineering Mathematics | 0 | 1
MATH 111 | Calculus 1 | 4 | 0
ES 133 | Computer-aided Drafting | 0 | 1
GE Math | Mathematics in the Modern World | 3 | 0
GE PurCom | Purposive Communication | 3 | 0
CHEM 121 | Chemistry for Engineers | 3 | 1
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
Math 112 | Calculus 2 | 4 | 0
Phys 122 | Physics for Engineers | 3 | 1
GE Entrep | The Entrepreneurial Mind | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
CPE 143 | Computer Programming | 0 | 1
GE USelf | Understanding the Self | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
Math 113 | Differential Equations | 3 | 0
EE 201 | Electrical Circuits 1 | 3 | 1
Math 114 | Engineering Data Analysis | 3 | 0
IC 104 | Review in Mathematics | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE STS | Science, Technology and Society | 2 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
Math 161 | Engineering Mathematics for EE | 3 | 0
EE 202 | Electrical Circuits 2 | 3 | 1
ECE 201 | Electronic Circuits: Devices and Analysis | 3 | 1
ES 262 | Basic Thermodynamics | 2 | 0
GE ArtApp | Art Appreciation | 0 | 1
GE ConWorld | The Contemporary World | 3 | 0
ES 255 | Engineering Mechanics | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
EE 301 | Numerical Methods and Analysis | 2 | 1
ECE 371 | Logic Circuits and Switching Theory | 2 | 0
ES 261 | Fundamentals of Deformable Bodies | 3 | 0
ES 302 | Fluid Mechanics | 2 | 0
ES 137 | Engineering Economics | 3 | 0
ECE 252 | Electromagnetics | 2 | 0
EE 311 | Industrial Electronics | 3 | 1
EE 312 | Fundamentals of Electronic Communications | 3 | 0
EE 302 | Electrical Machines 1 | 1 | 1
## 3 2nd
CpE 371 | Microprocessor Systems | 2 | 0
ES 140 | Research Methods | 0 | 1
EE 304 | Electrical Apparatus and Devices | 2 | 1
EE 303 | Electrical Machines 2 | 3 | 1
ES 301 | Basic Occupational Safety and Health | 3 | 0
ES 246 | Environmental Science and Engineering | 2 | 0
EE 305 | EE Law, Codes, and Professional Ethics | 2 | 0
ECE 357 | Feedback and Control Systems | 2 | 0
GE Eth | Ethics | 3 | 0
## 3 summer
Practicum | On-the-Job Training (240 Hours) | 2 | 0 | noroom
## 4 1st
ES 142 | Materials Science and Engineering | 2 | 0
EE 401 | Electrical Standards and Practices | 0 | 1
EE 402 | Electrical Systems and Illumination Engineering Design | 3 | 2
EE 481 | Professional Elective 1 (Power Systems Protection) | 3 | 0
EE 164 | Management of Engineering Projects | 2 | 0
EE 422 | Research Project or Capstone Design Project for EE | 0 | 1
EE 403 | Instrumentation and Control | 2 | 1
IC 105 | EE Review 2 (General Engineering Review) | 0 | 1
## 4 2nd
EE 431 | Power Systems Analysis | 3 | 1
EE 432 | Fundamentals of Power Plant Engineering Design | 0 | 1
EE 433 | Distribution Systems and Substation Design | 2 | 1
EE 482 | Professional Elective 2 (Electrical Audit Evaluation) | 3 | 0
ES 138 | Technopreneurship | 3 | 0
ES 484 | Seminars/Colloquia & Field Trips | 0 | 1
IC 106 | EE Review 3 | 0 | 1
GE EnviSci | Environmental Science | 3 | 0
""")

add_old('BSCPE', """
## 1 1st
CpE 141 | Computer Engineering as a Discipline | 2 | 0
CpE 162 | Programming Logic and Design | 0 | 2
Math 111 | Calculus 1 | 5 | 0
CHEM 121 | Chemistry for Engineers | 3 | 1
GE STS | Science, Technology, and Society | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
Math 112 | Calculus 2 | 5 | 0
Phys 122 | Physics for Engineers | 3 | 1
GE LITE | Living in the IT Era | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
CpE 263 | Data Structures and Algorithms | 0 | 2
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
Math 113 | Differential Equations | 3 | 0
CpE 164 | Object Oriented Programming | 0 | 2
Math 114 | Engineering Data Analysis | 3 | 0
CpE 251 | Discrete Mathematics | 3 | 0
ECE 241 | Fundamentals of Electrical Circuits | 3 | 1
ES 133 | Computer-Aided Drafting | 0 | 1
ES 137 | Engineering Economics | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
CpE 361 | Computer Engineering Drafting and Design | 0 | 1
CpE 165 | Database Management System | 0 | 1
CpE 265 | Software Design | 3 | 1
ECE 242 | Fundamentals of Electronic Circuits | 3 | 1
ES 143 | Research Methods | 2 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
CpE 372 | Logic Circuits and Design | 3 | 1
CpE 252 | Numerical Methods | 3 | 0
GE Eth | Ethics | 3 | 0
CpE 373 | Operating Systems | 3 | 0
CpE 375 | Data and Digital Communications | 3 | 0
ES 138 | Technopreneurship | 3 | 0
CpE 379 | Fundamentals of Mixed Signals and Sensors | 3 | 0
## 3 2nd
CpE 343 | Basic Occupational Health and Safety | 3 | 0
CpE 344 | CpE Laws and Professional Practice | 2 | 0
CpE 376 | Computer Networks and Security | 3 | 1
CpE 474 | Computer Architecture and Organization | 3 | 1
CpE 378 | Feedback and Control Systems | 3 | 0
CpE 366 | Introduction to HDL | 0 | 1
CpE Elective 1 | Cognate/Elective Course 1 | 2 | 1
## 3 summer
OJT | On-the-Job Training (240 Hours) | 3 | 0 | noroom
## 4 1st
CpE 445 | Emerging Technologies in CpE | 3 | 0
CpE 453 | Digital Signal Processing | 3 | 1
CpE 371 | Microprocessors | 3 | 1
CpE 482 | CpE Practice and Design 1 | 0 | 1
CpE 492 | Embedded Systems | 3 | 1
GE Hist | Readings in Philippine History | 3 | 0
CpE Elective 2 | Cognate/Elective Course 2 | 2 | 1
## 4 2nd
CpE 483 | CpE Practice and Design 2 | 0 | 2
CpE 484 | Seminars and Field Trips | 0 | 1
CpE Elective 3 | Cognate/Elective Course 3 | 2 | 1
GE ArtApp | Art Appreciation | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
""")

add_old('BSECE', """
## 1 1st
MATH 101 | Basic Engineering Mathematics | 0 | 1
MATH 111 | Calculus 1 | 4 | 1
MATH 114 | Engineering Data Analysis | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE USelf | Understanding the Self | 3 | 0
CHEM 121 | Chemistry for Engineers | 3 | 1
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
MATH 112 | Calculus 2 | 4 | 1
PHYS 122 | Physics for Engineers | 3 | 1
ES 133 | Computer Aided Drafting | 0 | 1
GE ArtApp | Art Appreciation | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
MATH 113 | Differential Equations | 2 | 1
EE 201 | Circuits 1 | 3 | 1
ECE 254 | Electronic 1: Electronic Devices and Circuits | 3 | 1
ES 242 | Material Science and Engineering | 3 | 0
PHYS 141 | Physics 2 | 3 | 1
ES 246 | Environmental Science and Engineering | 3 | 0
CpE 164 | Computer Programming (Python/Mathlab) | 0 | 2
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
MATH 151 | Advanced Engineering Mathematics for ECE | 3 | 1
EE 202 | Circuits 2 | 3 | 1
ECE 355 | Electronics 2: Electronic Circuit Analysis and Design | 3 | 1
ECE 252 | Electromagnetics | 4 | 0
GE PurComm | Purposive Communication | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ECE 371 | Digital Electronics 1: Logic Circuits and Switching Theory | 3 | 1
ECE 356 | Electronics 3: Electronics Systems and Design | 3 | 1
ECE 482 | Design 1/Capstone Project 1 | 0 | 1
ES 140 | Methods of Research | 3 | 0
ES 239 | Engineering Management | 2 | 0
ECE 362 | Communication 1: Principles of Communication Systems | 3 | 1
GE Entrep | The Entrepreneurial Mind | 3 | 0
## 3 2nd
ECE 372 | Digital Electronics 2: Microprocessor, Microcontroller Systems & Design | 3 | 1
ECE 363 | Communication 2: Modulation and Coding Techniques | 3 | 1
ECE 357 | Feedback and Control Systems | 3 | 1
ECE 361 | Signals, Spectra, Signal Processing | 3 | 1
ECE 333 | ECE Elective 1: Analog IC Design | 2 | 1
## 3 summer
OJT | On-the-Job Training (240 Hours) | 3 | 0 | noroom
## 4 1st
ECE 483 | Design 2/Capstone Project 2 | 0 | 1
ECE 465 | Communication 4: Transmission Media and Antenna System & Design | 3 | 1
ECE 464 | Communication 3: Data Communications | 3 | 1
ECE 434 | ECE Elective 2: Digital IC Design | 3 | 1
IC 103 | ECE Elective 3: ECE Review 1 | 0 | 1
GE Rizal | Life and Works of Rizal | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
## 4 2nd
ECE 453 | ECE Laws, Contracts, Ethics, Standards & Safety | 3 | 0
IC 104 | ECE Elective 4: ECE Review 2 | 0 | 1
ES 237 | Engineering Economics | 3 | 0
ES 438 | Technopreneurship 101 | 3 | 0
ES 484 | Seminars/Colloquium | 0 | 1
GE STS | Science, Technology and Society | 3 | 0
GE Eth | Ethics | 3 | 0
""")

add_old('BSCE', """
## 1 1st
MATH 110 | Linear Algebra with MATHLAB Applications | 0 | 1
MATH 111 | Calculus 1 | 3 | 1
CHEM 121 | Chemistry for Engineers | 3 | 1
GE PurComm | Purposive Communication | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
ES 130 | Civil Engineering Orientation | 2 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE Math | Mathematics in the Modern World | 3 | 0
Math 112 | Calculus 2 | 3 | 1
Phys 122 | Physics for Engineers | 3 | 1
GE USelf | Understanding the Self | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ES 134 | Statics of Rigid Bodies | 3 | 0
ES 137 | Engineering Economics | 3 | 0
ES 141 | Engineering Utilities 1 (Basic EE) | 3 | 0
ES 142 | Engineering Utilities 2 (Basic ME) | 3 | 0
MATH 113 | Differential Equations | 2 | 1
MATH 114 | Engineering Data Analysis | 2 | 1
GE Rizal | Life and Works of Rizal | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ES 135 | Dynamics of Rigid Bodies | 2 | 0
ES 136 | Mechanics of Deformable Bodies | 3 | 1
ES 131 | Engineering Drawing and Plans | 0 | 1
ES 132 | Computer Fundamentals and Programming | 0 | 2
GE EnviSci | Environmental Science | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
GE Eth | Ethics | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
CE 245 | Fundamentals of Surveying | 2 | 2
GEOL 123 | Geology for Civil Engineers | 2 | 0
CE 360 | Structural Theory | 3 | 1
MATH 115 | Numerical Solutions to CE Problems | 2 | 1
ES 133 | Computer-Aided Drafting | 0 | 1
CE 371 | Hydraulics | 4 | 1
ES 139 | Engineering Management | 2 | 0
## 3 2nd
CE 361 | Principles of Steel Design | 2 | 1
CE 346 | Highway and Railroad Engineering | 3 | 0
CE 351 | Construction Materials & Testing | 2 | 1
CE 362 | Principles of Reinforced/Prestressed Concrete | 3 | 1
CE 370 | Hydrology | 2 | 0
CE 480 | Geotechnical Engineering 1 (Soil Mechanics) | 3 | 1
CE 498 | CE Project 1 | 1 | 1
## 3 summer
CE Practicum | On-the-Job Training (240 Hours) | 3 | 0 | noroom
## 4 1st
CE 354 | Building Systems Design | 2 | 1
ES 138 | Technopreneurship | 3 | 0
CE 499 | CE Project 2 | 1 | 1
CE 347 | Principles of Transportation Engineering | 3 | 0
CE 455 | Quantity Surveying | 1 | 1
ProCourse 1 | Professional Course - Specialization 1 | 3 | 0
ProCourse 2 | Professional Course - Specialization 2 | 3 | 0
## 4 2nd
CE 453 | Construction Methods and Project Management | 3 | 0
CE 491 | CE Engineering Correlation Course | 0 | 3
CE 452 | CE Law, Ethics and Contracts | 2 | 0
ProCourse 3 | Professional Course - Specialization 3 | 1 | 2
ProCourse 4 | Professional Course - Specialization 4 | 3 | 0
ProCourse 5 | Professional Course - Specialization 5 | 3 | 0
""")

# Old BET-family programs (CMO 86 s. 2017, effective A.Y. 2022-2023), keyed by their NEW program code.
add_old('BET-MET-AT', """
## 1 1st
AET 111 | Overview of the Vehicle | 2 | 1
BOSH | Basic Occupational Safety and Health | 3 | 0
Auto Mat | Automotive Material & Manufacturing | 3 | 0
Math 1 | Calculus 1 | 5 | 0
Physics | Physics for Engineering Technology | 3 | 1
GE Math | Mathematics in the Modern World | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
AET 121 | Engine and Auxiliary System | 1 | 2
AET 122 | Fuel System | 1 | 2
B Elec. Eng'g. | Basic Electrical Engineering | 2 | 1
Math 2 | Calculus 2 | 5 | 0
Engg. Sci. | Mechanics of Deformable Bodies | 3 | 0
Chem | Chemistry for Engineering Technology | 3 | 1
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
AET 211 | Power Train and Under Carriage System | 1 | 2
AET 212 | Automotive Electrical and Electronics System | 1 | 2
Comp. Prog. 1 | Fundamentals of Programming | 2 | 1
Engg. DA | Engineering Data Analysis | 3 | 0
B. Elex. | Basic Electronics | 2 | 1
Mat Sci. | Material Science and Engineering | 2 | 0
GE EnviSci | Environmental Science | 3 | 0
Elec. Pne. HC | Electro-Pneumatics & Hydraulic Control Circuit | 1 | 1
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
AET 221 | Automotive Heating, Ventilating & Air Conditioning | 1 | 2
AET 222 | Emission Control System Servicing | 1 | 1
Thermo | Thermodynamics | 3 | 0
Comp. Prog. 2 | Object Oriented Programming | 2 | 1
DC/AC | DC/AC Machinery | 2 | 1
GE Eth | Ethics | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
Dyna Rib | Dynamics of Rigid Bodies | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
AET 311 | Automotive Servicing | 1 | 2
AET 312 | Engine Management System | 2 | 1
Metro | Metrology | 2 | 1
Ma TP | Machine Tools and Process 1 | 1 | 1
Flu Mech | Fluid Mechanics | 3 | 0
Weld Pro | Welding Process | 2 | 1
GE STS | Science, Technology and Society | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
GE USelf | Understanding the Self | 3 | 0
## 3 2nd
AET 321 | Introduction to Autotronics System | 2 | 1
AET 322 | Electronic Controlled Body Management System | 1 | 2
Engg. Eco. | Engineering Economics | 3 | 0
GE Rizal | Life & Works of Rizal | 3 | 0
GE Techno | Technopreneurship | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
Engg. Mgt. | Engineering Maintenance and Management | 2 | 0
Pro. Dev. 1 with IPR | Project Development 1 with Intellectual Property Rights | 2 | 1
## 4 1st
AET 411 | Heavy Equipment Fundamentals | 1 | 1
AET 412 | Driving (Light Vehicle) | 1 | 1
CAD | Computer-Aided Drafting | 0 | 1
Pro. Dev. 2 | Project Development 2 | 0 | 2
DND | Destructive & Non-Destructive Testing | 1 | 1
Auto. Engr | Garage Supervision | 1 | 0
GE Hist | Readings in Philippine History | 3 | 0
QCIS | Quality Control and Inspection System | 2 | 0
LC | New Labor Code | 3 | 0
MNGT 1 | Human Behavior in Industrial Organization | 3 | 0
## 4 2nd
AET 421 | On-the-Job Training (720 Hours) | 15 | 0 | noroom
""")

add_old('BET-MET-MT', """
## 1 1st
MT 111 | Introduction to BET | 2 | 0
Math 1 | Calculus 1 | 5 | 0
Chem | Chemistry for Engineering Technology | 3 | 1
GE ConWorld | The Contemporary World | 3 | 0
CADD | Computer Aided Drafting and Design 2D/3D | 2 | 1
GE Math | Mathematics in the Modern World | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
MT 112 | Basic Gas and Arc Welding Technology | 1 | 2
Math 2 | Calculus 2 | 5 | 0
B Electrl Eng | Basic Electrical Engineering | 2 | 1
Physics | Physics for Engineering Technology | 3 | 1
GE STS | Science, Technology and Society | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
GE USelf | Understanding the Self | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
MT 211 | Machining Processes 1 with Metrology | 1 | 3
Eng'g. DA | Engineering Data Analysis | 3 | 0
Thermo | Thermodynamics | 3 | 0
SRB | Statics of Rigid Bodies | 3 | 0
PCM | Planning and Costing Manufacture | 2 | 0
Dyna Rib | Dynamics of Rigid Bodies | 2 | 0
Eng'g. Econ | Engineering Economics | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
MT 213 | Machining Processes 2 with Heat Treatment | 1 | 3
Kine | Kinematics of Machinery | 2 | 1
GE Hist | Readings in Philippine History | 3 | 0
Flu. Mech | Fluid Mechanics | 3 | 0
B. Elx | Basic Electronics | 2 | 1
Mech DB | Mechanics of Deformable Bodies | 3 | 0
Comp Prog. 1 | Computer Fundamentals and Programming | 2 | 1
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
MT 311 | Machining Processes 3 with CNC Lathe | 1 | 3
GE LITE | Living in the IT Era | 3 | 0
Pro. Dev. 1 with IPR | Project Development 1 with IPR | 2 | 1
AC/DC | AC/DC Machinery | 2 | 1
Mat. Sci. | Materials Science and Engineering | 2 | 0
GE Techno | Technopreneurship | 3 | 0
Pneu | Pneumatics/Electro Pneumatics, Hydro and Control | 1 | 1
Comp Prog. 2 | Object Oriented Programming | 2 | 1
## 3 2nd
MT 312 | Machine Tools Processes 4 with CNC Milling | 2 | 3
Hyd | Hydraulics | 1 | 1
Eng'g. Mngt | Engineering Maintenance and Management | 2 | 0
PMH | Planning Materials and Handling | 3 | 0
Pro. Dev. 2 | Project Development 2 | 0 | 2
GE Rizal | Life and Works of Rizal | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
QCIS | Quality Control and Inspection System | 2 | 0
## 4 1st
MT 411 | Destructive and Non-Destructive Testing | 1 | 1
MT 412 | Manufacturing Process | 3 | 0
MT 413 | Jigs and Fixtures | 3 | 0
MT 414 | Tool and Die Design and Applications | 3 | 0
MT 415 | Tool and Die Making | 0 | 3
BOSH | Basic Occupational Safety and Health | 3 | 0
GE Eth | Ethics | 3 | 0
LC | Labor Code | 3 | 0
## 4 2nd
EET 417 | On-the-Job Training (750 Hours) | 15 | 0 | noroom
""")

add_old('BET-ECT', """
## 1 1st
ExET 111 | Introduction to Electronics Eng'g Technology | 2 | 0
CAD | Computer Aided Drafting | 0 | 1
Math 1 | Calculus 1 | 5 | 0
Physics | Physics for Engineering Technology | 3 | 1
GE Math | Mathematics in the Modern World | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
GE STS | Science, Technology & Society | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ExET 112 | Electrical Circuits 1 | 3 | 1
BOSH | Basic Occupational Safety and Health | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
Chem | Chemistry for Engineering Technology | 3 | 1
Math 2 | Calculus 2 | 5 | 0
Flu. Mech. | Fluid Mechanics | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ExET 211 | Electronics Circuits and Devices | 3 | 1
ExET 212 | Electrical Circuits 2 | 3 | 1
Eng'g Mech. | Engineering Mechanics | 3 | 0
Thermo | Thermodynamics | 3 | 0
Comp. Prog. 1 | Computer Fundamentals and Programming | 2 | 1
GE PurComm | Purposive Communication | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ExET 213 | Electronic Circuits Analysis & Applications | 3 | 1
ExET 214 | Principles of Communication Systems | 3 | 1
ExET 215 | Logic Circuits and Switching Theory | 3 | 1
Eng'g DA | Engineering Data Analysis | 3 | 0
GE USelf | Understanding the Self | 3 | 0
Comp. Prog. 2 | Object Oriented Programming | 2 | 1
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ExET 311 | ECE Laws, Contracts, Ethics, Standards and Safety | 3 | 0
ExET 312 | Industrial Electronics | 2 | 2
ExET 313 | Microprocessor & Microcontroller System | 3 | 1
ExET 314 | Energy Conversion | 3 | 1
ExET 315 | Data and Digital Communications | 3 | 1
GE ArtApp | Art Appreciation | 3 | 0
Pro Dev 1 with IPR | Project Development 1 with Intellectual Property Rights | 2 | 1
## 3 2nd
ExET 316 | Transmission Media and Antenna System | 3 | 1
ECE Elect 1 | ECE Elective 1 (Power Electronics) | 3 | 0
ECE Elect 2 | ECE Elective 2 (Instrumentation and Control) | 1 | 2
GE Techno | Technopreneurship | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
Eng'g Econ. | Engineering Economics | 3 | 0
LC | Labor Code | 3 | 0
Pro Dev 2 | Project Development 2 | 0 | 2
## 4 1st
ExET 412 | Feedback & Control System | 3 | 1
ExET 413 | Programmable Logic Controller | 3 | 1
ExET 414 | Pneumatics / Electro-Pneumatics | 2 | 3
GE Rizal | Life and Works of Rizal | 3 | 0
GE Eth | Ethics | 3 | 0
Mngt. 1 | Human Behavior in Industrial Organization | 3 | 0
## 4 2nd
ExET 415 | On-the-Job Training (720 Hours) | 15 | 0 | noroom
""")

add_old('BET-MET-ART', """
## 1 1st
HVACR 111 | Introduction to BET | 2 | 0
GE Math | Mathematics in the Modern World | 3 | 0
Math 1 | Calculus 1 | 5 | 0
Chem | Chemistry for Engineering Technology | 3 | 1
GE ConWorld | The Contemporary World | 3 | 0
CADD | Computer Aided Drafting and Design 2D/3D | 2 | 1
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
HVACR 122 | HVACR Code & Standard | 2 | 0
B. Electrl. Eng | Basic Electrical Engineering | 2 | 1
Metro | Metrology | 2 | 1
Physics | Physics for Engineering Technology | 3 | 1
Math 2 | Calculus 2 | 5 | 0
SRB | Statics of Rigid Bodies | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
HVACR 211 | Workshop Practice 1 | 0 | 2
HVACR 212 | Refrigeration Fundamentals | 3 | 0
Thermo | Thermodynamics | 3 | 0
B. Elx | Basic Electronics | 2 | 1
Eng'g Econ | Engineering Economics | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
Dyna Rib | Dynamics of Rigid Bodies | 2 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
HVACR 223 | Air-Conditioning Fundamentals | 3 | 0
HVACR 224 | Workshop Practice 2 | 0 | 2
Mat. Sci. | Material Science and Engineering | 2 | 0
BOSH | Basic Occupational Safety and Health | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
Eng'g DA | Engineering Data Analysis | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
HVACR 315 | Refrigeration Application | 1 | 2
AC/DC | AC/DC Machinery | 2 | 1
Weld Pro | Welding Process | 2 | 1
Flu. Mech | Fluid Mechanics | 2 | 0
Pro. Dev. 1 with IPR | Project Development 1 with IPR | 2 | 1
GE ArtApp | Art Appreciation | 3 | 0
Comp Prog. 1 | Computer Fundamentals and Programming | 2 | 1
Mech DB | Mechanics of Deformable Bodies | 3 | 0
## 3 2nd
HVACR 327 | Air-Conditioning Application | 1 | 2
GE Eth | Ethics | 3 | 0
Ma TP | Machine Tools and Process | 3 | 1
Pro. Dev. 2 | Project Development 2 | 0 | 2
GE Techno | Technopreneurship | 3 | 0
LC | Labor Code | 3 | 0
Hyd | Hydraulics | 2 | 1
Mngt. 1 | Human Behavior in Industrial Organization | 3 | 0
## 4 1st
HVACR 419 | Instrumentation & Control System | 2 | 1
Eng'g Mgnt | Engineering Management | 2 | 0
Comp Prog. 2 | Object Oriented Programming | 2 | 1
Maint Mngt | Maintenance & Management | 2 | 0
DND | Destructive & Non-Destructive Testing | 1 | 1
Pneu | Pneumatics/Electro Pneumatics, Hydro and Controls | 2 | 1
QCIS | Quality Control & Inspection System | 2 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
## 4 2nd
HVACR 402 | On-the-Job Training (720 Hours) | 15 | 0 | noroom
""")

add_old('BET-EET', """
## 1 1st
EET 111 | Introduction to BET (Electrical Engineering Technology) | 2 | 0
Math 1 | Calculus 1 | 5 | 0
Chem | Chemistry for Engineering Technology | 3 | 1
Physics | Physics for Engineering Technology | 3 | 1
GE Math | Mathematics in the Modern World | 3 | 0
CAD | Computer Aided Drafting | 0 | 2
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
EET 112 | Electronic Circuits, Devices and Application | 3 | 1
GE LITE | Living in the IT Era | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
Math 2 | Calculus 2 | 5 | 0
Eng'g. Mech. | Engineering Mechanics | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
EET 211 | Electrical Circuit 1 | 3 | 1
EET 212 | Industrial Electronics | 3 | 1
BOSH | Basic Occupational Safety and Health | 3 | 0
Thermo | Thermodynamics | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE USelf | Understanding the Self | 3 | 0
Comp. Prog. 1 | Computer Fundamentals and Programming | 2 | 1
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
EET 213 | Electrical Circuit 2 | 3 | 1
EET 214 | Logic Circuit and Switching Theory | 3 | 1
EET 215 | Fundamentals of Electronic Communications | 3 | 0
Flu Mech | Fluid Mechanics | 3 | 0
Comp. Prog. 2 | Object Oriented Programming | 2 | 1
GE PurComm | Purposive Communication | 3 | 0
GE Eth | Ethics | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
EET 311 | Electrical Machines | 3 | 1
EET 312 | Programmable Logic Control | 3 | 1
EET 313 | Microprocessor System | 3 | 1
EET 314 | EE Law's Codes, Standard and Ethics | 2 | 0
GE STS | Science, Technology and Society | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE Techno | Technopreneurship | 3 | 0
## 3 2nd
EET 315 | Principle of Power Generation, Transmission and Distribution | 3 | 0
EET 316 | Electrical Wiring System | 3 | 1
EET 317 | Motor Control | 3 | 1
Pro Dev 1 with IPR | Project Development 1 with Intellectual Property Rights | 2 | 1
Mngt 1 | Human Behavior in Industrial Organization | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
LC | Labor Code | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
## 4 1st
EET 411 | Pneumatic and Electro Pneumatic Control | 3 | 2
EET 412 | Instrumentation and Control | 3 | 1
EET 413 | Auxiliary System | 1 | 1
EET 415 | Electro Transport Technology | 2 | 0
EET 416 | Marine Electric Equipment, Devices and Maintenance | 2 | 0
Eng'g. Mngt. | Engineering Management | 2 | 0
Eng'g Econ. | Engineering Economics | 3 | 0
Pro Dev 2 | Project Development 2 | 0 | 2
## 4 2nd
EET 417 | On-the-Job Training (750 Hours) | 15 | 0 | noroom
""")

add_old('BET-MET-WAFT', """
## 1 1st
WF 111 | Introduction to BET | 2 | 0
WF 112 | Oxy-Acetylene Welding | 1 | 2
Math 1 | Calculus 1 | 5 | 0
Chem | Chemistry for Engineering Technology | 3 | 1
Physics | Physics for Engineering Technology | 3 | 1
GE Math | Mathematics in the Modern World | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
WF 113 | Basic Shielded-Metal Arc Welding | 1 | 2
WF 114 | Welding Handtools and Metrology | 2 | 0
Math 2 | Calculus 2 | 5 | 0
B Electrl. Eng | Basic Electrical Engineering | 2 | 1
GE ConWorld | The Contemporary World | 3 | 0
CADD | Computer Aided Drafting and Design 2D/3D | 2 | 1
GE ArtApp | Art Appreciation | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
WF 211 | Advanced Shielded Metal Arc Welding | 1 | 3
WF 212 | Welding Design, Symbols and Applications | 2 | 0
Eng'g. DA | Engineering Data Analysis | 3 | 0
Thermo | Thermodynamics | 3 | 0
SRB | Statics of Rigid Bodies | 3 | 0
GE USelf | Understanding the Self | 3 | 0
Eng'g. Econ | Engineering Economics | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
WF 213 | Basic Gas Tungsten Arc Welding | 1 | 2
Dyna Rib | Dynamics of Rigid Bodies | 2 | 0
Kine | Kinematics of Machinery | 2 | 1
PCM | Planning and Costing Manufacture | 2 | 0
Flu. Mech | Fluid Mechanics | 2 | 0
B. Elx | Basic Electronics | 2 | 1
Mech DB | Mechanics of Deformable Bodies | 3 | 0
Comp Prog. 1 | Computer Fundamentals of Programming | 2 | 1
GE STS | Science, Technology and Society | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
WF 311 | Advanced Gas Tungsten Arc Welding | 1 | 3
QCIS | Quality Control and Inspection System | 2 | 0
Pro. Dev. 1 with IPR | Project Development 1 with Intellectual Property Rights | 2 | 1
AC/DC | AC/DC Machinery | 2 | 1
Mat. Sci. | Materials Science and Engineering | 2 | 0
GE Techno | Technopreneurship | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
Hyd. | Hydraulics | 1 | 2
Comp Prog. 2 | Object Oriented Programming | 2 | 1
## 3 2nd
WF 312 | Gas Metal Arc Welding/Flux Cored Arc Welding | 1 | 3
Eng'g Mngt | Maintenance and Eng'g Management | 2 | 0
Pro. Dev. 2 | Project Development 2 | 0 | 2
GE PurComm | Purposive Communication | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
Mngt. 1 | Human Behavior in Industrial Organization | 3 | 0
LC | Labor Code | 3 | 0
## 4 1st
WF 411 | Destructive and Non-Destructive Testing | 1 | 1
WF 412 | Welding Fabrication and Construction | 1 | 3
BOSH | Basic Occupational Safety and Health | 3 | 0
Pneu | Pneumatics/Electro Pneumatics, Hydro and Controls | 2 | 1
PMH | Planning Materials and Handling | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Eth | Ethics | 3 | 0
## 4 2nd
WF 414 | On-the-Job Training (750 Hours) | 15 | 0 | noroom
""")

# CCIS, CBT, CAS and CTE prospectuses (they add to CURRICULA, OLD, NEW_PROGRAMS and PREFIX).
from . import curricula_more  # noqa: E402,F401

# CAAS and Graduate School prospectuses (they also add NEW_COLLEGES).
from . import curricula_gs_caas  # noqa: E402,F401
