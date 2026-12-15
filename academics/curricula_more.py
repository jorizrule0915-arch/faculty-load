"""Official prospectuses of CCIS, CBT, CAS and CTE (from the CDO monitoring sheet), same format as curricula.py.

New ("2025 Curricula") ones are effective A.Y. 2026-2027; old ("2022 Curricula") ones serve the older batches.
Every semester's lec/lab sub-total was checked against the printed sub-total.
"""
from .curricula import NEW_PROGRAMS, PREFIX, RENAMED, add, add_old

NEW = ('2025 Curricula', 2026)
OLD22 = ('2022 Curricula', 2022)

# Programs these prospectuses need that may not exist yet: code: (name, college); section prefixes.
NEW_PROGRAMS.update({
    'BSIT': ('Bachelor of Science in Information Technology', 'CCIS'),
    'BSCS': ('Bachelor of Science in Computer Science', 'CCIS'),
    'BSIS': ('Bachelor of Science in Information Systems', 'CCIS'),
    'BSHM': ('Bachelor of Science in Hospitality Management', 'CBT'),
    'BSTM': ('Bachelor of Science in Tourism Management', 'CBT'),
    'BIndTech-AT': ('Bachelor of Industrial Technology major in Automotive Technology', 'CBT'),
    'BIndTech-ELT': ('Bachelor of Industrial Technology major in Electrical Technology', 'CBT'),
    'BIndTech-ELX': ('Bachelor of Industrial Technology major in Electronics Technology', 'CBT'),
    'BIndTech-ADT': ('Bachelor of Industrial Technology major in Architectural Drafting Technology', 'CBT'),
    'BIndTech-MT': ('Bachelor of Industrial Technology major in Mechanical Technology', 'CBT'),
    'BIndTech-HVACR': ('Bachelor of Industrial Technology major in Heating, Ventilation, Air-Conditioning and '
                       'Refrigeration Technology', 'CBT'),
    'BIndTech-WAFT': ('Bachelor of Industrial Technology major in Welding and Fabrication Technology', 'CBT'),
    'BHumServ': ('Bachelor in Human Services', 'CAS'),
    'BECED': ('Bachelor of Early Childhood Education', 'CTE'),
    'BTLED-AFA': ('Bachelor of Technology and Livelihood Education major in Agri-Fishery Arts', 'CTE'),
})
# Codes renamed to match the CDO monitoring sheet (the program keeps its courses, sections and teachers).
RENAMED.update({
    'ABENG': ('ABEL', 'Bachelor of Arts in English Language'),
    'BHUMS': ('BHumServ', 'Bachelor in Human Services'),
})
PREFIX.update({
    'BSIT': 'IT', 'BSCS': 'CS', 'BSIS': 'IS', 'BSHM': 'HM', 'BSTM': 'TM',
    'BIndTech-AT': 'INDAT', 'BIndTech-ELT': 'INDELT', 'BIndTech-ELX': 'INDELX', 'BIndTech-ADT': 'INDADT',
    'BIndTech-MT': 'INDMT', 'BIndTech-HVACR': 'INDHVACR', 'BIndTech-WAFT': 'INDWAFT', 'BHumServ': 'HUMS', 'ABEL': 'ABEL',
    'BECED': 'ECED', 'BTLED-AFA': 'TLEAFA',
})

# ============================================================================ CCIS

# BSIT — CMO 25 s. 2015, effective A.Y. 2026-2027.
add('BSIT', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
GESTM 13 | Living in the IT Era | 3 | 0
ITECC 111 | Introduction to Computing | 2 | 1
ITECC 112 | Fundamentals of Programming | 2 | 1
PATHFit 1 | Movement and Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 5 | Purposive Communication | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
ITEIC 111 | Analytical Methods in Computing | 2 | 1
ITPC 111 | Introduction to Human Computer Interaction | 2 | 1
ITPC 112 | Discrete Mathematics | 3 | 0
ITECC 113 | Intermediate Programming | 2 | 1
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 2 | Readings in the Philippine History | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
ITECC 121 | Data Structures and Algorithm | 2 | 1
ITPE 121 | Object Oriented Programming | 2 | 1
ITEIC 121 | Multimedia Animation and Game Development | 2 | 1
ITEIC 122 | Computer Aided Design (CAD) | 2 | 1
ITEIC 123 | Installation of Hardware and Software | 2 | 1
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 3 | The Contemporary World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
ITPC 121 | Networking 1 | 2 | 1
ITPE 122 | Web Development | 2 | 1
ITPC 122 | Quantitative Methods (including Modeling and Simulation) | 2 | 1
ITECC 122 | Information Management | 2 | 1
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GEAH 6 | Art Appreciation | 3 | 0
ITEIC 131 | Mobile Applications | 2 | 1
ITPE 131 | IOT Applications | 2 | 1
ITPC 131 | Networking 2 | 2 | 1
ITPC 132 | Information Assurance and Security 1 | 2 | 1
ITPC 133 | Advanced Database System | 2 | 1
ITPC 134 | Integrative Programming and Technologies 1 | 2 | 1
## 3 2nd
ITPC 135 | Capstone Project 1 | 2 | 1
ITPC 136 | Information Assurance and Security 2 | 2 | 1
ITPE 132 | Platform Technologies | 2 | 1
ITECC 131 | Application Development and Emerging Technologies with AI | 2 | 1
ITPE 133 | Integrative Programming and Technologies 2 | 2 | 1
## 4 1st
ITPC 141 | Capstone Project 2 | 2 | 1
ITPC 142 | System Administration and Maintenance | 2 | 1
ITPC 143 | System Integration and Architecture | 2 | 1
ITPC 144 | Social Issues and Professional Practices | 3 | 0
## 4 2nd
ITPC 145 | Practicum/On-Job Training (500 hrs) | 0 | 6 | noroom
""")

add_old('BSIT', """
## 1 1st
ITE 111 | Introduction to Computing | 2 | 1
ITE 112 | Fundamentals of Programming | 2 | 1
GE Entrep | The Entrepreneurial Mind | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ITE 121 | Intermediate Programming | 2 | 1
IT 122 | Introduction to Human Computer Interaction | 2 | 1
IT 123 | Discrete Mathematics | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ITE 211 | Data Structures and Algorithm | 2 | 1
IT 212 | Object Oriented Programming | 2 | 1
IT 213 | Platform Technologies | 2 | 1
IT 214 | Human Computer Interaction 2 | 2 | 1
ITE 215 | Installation of Hardware and Software | 2 | 1
GE EnviSci | Environmental Science | 3 | 0
GE Hist | Readings in the Philippine History | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ITE 221 | Information Management | 2 | 1
IT 222 | Networking 1 | 2 | 1
IT 223 | Integrative Programming and Technologies 1 | 2 | 1
IT 224 | Quantitative Methods (including Modeling and Simulation) | 2 | 1
GE STS | Science, Technology and Society | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE Eth | Ethics | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ITE 311 | Networking 2 | 2 | 1
IT 312 | System Integration and Architecture 1 | 2 | 1
IT 313 | Advanced Database System | 2 | 1
IT 314 | Web Development | 2 | 1
ITE 315 | Integrative Programming and Technologies 2 | 2 | 1
ITE 316 | Multimedia Animation and Game Development | 2 | 1
## 3 2nd
IT 321 | Capstone Project 1 | 2 | 1
IT 322 | Information Assurance and Security 1 | 2 | 1
IT 323 | Mobile Applications | 2 | 1
IT 324 | Social Issues and Professional Practices | 3 | 0
ITE 325 | Application Development and Emerging Technologies with AI | 2 | 1
IT 326 | IOT Applications | 2 | 1
## 4 1st
IT 411 | Capstone Project 2 | 2 | 1
IT 412 | System Administration and Maintenance | 2 | 1
IT 413 | Information Assurance and Security 2 | 2 | 1
IT 414 | Computer Aided Design (CAD) | 2 | 1
## 4 2nd
IT 421 | Practicum/On-Job Training (500 hrs) | 0 | 6 | noroom
""")

# BSCS — CMO 25 s. 2015, effective A.Y. 2026-2027. (Prospectus prints lab HOURS; 3 hrs = 1 lab unit.)
add('BSCS', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
MATH 1 | Foundational Course in Mathematics | 3 | 0
ITECC 111 | Introduction to Computing | 2 | 1
ITECC 112 | Fundamentals of Programming | 2 | 1
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 1 | Purposive Communication | 3 | 0
MATH 31 | Calculus 1 | 4 | 0
ITECC 113 | Intermediate Programming | 2 | 1
CSPC 111 | Discrete Structures 1 | 3 | 0
CSPC 112 | Human Computer Interaction | 2 | 1
CSIC 111 | Quantitative Methods (including Modeling and Simulation) | 2 | 1
PATHFIT 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESTM 5 | Science, Technology and Society | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
ITECC 121 | Data Structures and Algorithms | 2 | 1
CSPC 121 | Discrete Structures 2 | 3 | 0
CSPE 121 | Elective 1 (Graphics and Visual Computing) | 2 | 1
CSPC 122 | Algorithms and Complexity | 2 | 1
CSPC 123 | Research Methods in Computer Science | 3 | 0
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESTM 12 | People and the Earth's Ecosystem | 3 | 0
CSIC 121 | Data Mining | 2 | 1
ITECC 122 | Information Management | 2 | 1
CSPC 124 | Operating System | 3 | 0
CSPC 125 | Architecture and Organization | 3 | 0
CSPC 126 | Object-Oriented Programming | 2 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GEAH 2 | Art Appreciation | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
CSIC 131 | Geographic Information Systems | 2 | 1
ITECC 131 | Application Development and Emerging Technologies with AI | 2 | 1
CSPE 131 | Elective 2 (Intelligent System) | 2 | 1
CSPE 132 | Elective 3 (Computational Science) | 2 | 1
CSPC 131 | Software Engineering 1 | 2 | 1
## 3 2nd
GEAH 12 | Philippine Popular Culture | 3 | 0
CSPC 132 | Programming Languages | 2 | 1
CSPC 133 | Thesis Writing 1 | 3 | 0
CSPC 134 | Software Engineering 2 | 2 | 1
CSPC 135 | Automata Theory and Formal Languages | 3 | 0
CSPC 136 | Information Assurance and Security | 3 | 0
## 4 1st
GESS 8 | Ethics | 3 | 0
CSPC 141 | Thesis Writing 2 | 3 | 0
CSPC 142 | Networks and Communications | 2 | 1
CSPC 143 | Social Issues and Professional Practice | 3 | 0
## 4 2nd
CSPC 144 | Practicum/On-the-Job Training (500 hrs) | 0 | 6 | noroom
""")

add_old('BSCS', """
## 1 1st
ITE 111 | Introduction to Computing | 2 | 1
ITE 112 | Fundamentals of Programming | 2 | 1
Math Plus | Pre-Calculus | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ITE 121 | Intermediate Programming | 2 | 1
CS 121 | Discrete Structures 1 | 3 | 0
CS 122 | Human Computer Interaction | 2 | 1
CS 123 | Quantitative Methods (including Modeling and Simulation) | 2 | 1
Math 121 | Basic Calculus | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ITE 211 | Data Structures and Algorithms | 2 | 1
CS 211 | Discrete Structures 2 | 3 | 0
CS 212 | Elective 1 (Graphics and Visual Computing) | 2 | 1
CS 213 | Algorithms and Complexity | 2 | 1
CS 214 | Research Methods in Computer Science | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ITE 221 | Information Management | 2 | 1
CS 221 | Applied Operating Systems | 2 | 1
CS 222 | Architecture and Organization | 2 | 1
CS 223 | Object-Oriented Programming | 2 | 1
CS 224 | Data Mining | 2 | 1
GE Hist | Readings in Philippine History | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
CS 311 | Application Development and Emerging Technologies | 2 | 1
CS 312 | Automata Theory and Formal Languages | 3 | 0
CS 313 | Information Assurance and Security | 3 | 0
CS 314 | Software Engineering 1 | 2 | 1
CS 315 | Elective 2 (Intelligent System) | 2 | 1
GE ConWorld | The Contemporary World | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
## 3 2nd
CS 321 | Programming Languages | 2 | 1
CS 322 | Thesis Writing 1 | 3 | 0
CS 323 | Software Engineering 2 | 2 | 1
CS 324 | Elective 3 (Parallel and Distributed Computing) | 2 | 1
CS 325 | Social Issues and Professional Practice | 3 | 0
CS 326 | Geographic Information Systems | 2 | 1
## 4 1st
CS 411 | Thesis Writing 2 | 3 | 0
CS 412 | Networks and Communications | 2 | 1
GE Eth | Ethics | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
## 4 2nd
CS 421 | Practicum/On-the-Job Training (500 hrs) | 0 | 6 | noroom
""")

# BSIS — CMO 25 s. 2015, effective A.Y. 2026-2027. The prospectus lists "Living in the IT Era" as GESS 9 in 1-1
# although GESS 9 is Rizal in 2-2; recorded as GESTM 13 (its code in BSIT). 2-2 lec sub-total printed 10 (is 20).
add('BSIS', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESTM 13 | Living in the IT Era | 3 | 0
ISPE 111 | IS/IT Service Management | 3 | 0
ITECC 111 | Introduction to Computing | 2 | 1
ITECC 112 | Fundamentals of Programming (Computer Programming 1) | 2 | 1
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
ITEIC 111 | Analytical Methods to Computing | 2 | 1
ITECC 113 | Intermediate Programming (Computer Programming 2) | 2 | 1
ISPC 111 | Fundamentals of Information Systems | 3 | 0
ISPE 112 | Human Computer Interaction | 2 | 1
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESTM 11 | Environmental Science | 3 | 0
ITECC 121 | Data Structures and Algorithm | 2 | 1
ITEIC 121 | Multimedia Animation and Game Development | 2 | 1
ITEIC 123 | Installation of Hardware and Software | 2 | 1
ISPC 121 | Professional Issues in Information Systems | 3 | 0
ISPC 122 | IT Infrastructure and Network Technologies | 2 | 1
ISPC 123 | Organizational and Management Concepts | 3 | 0
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 3 | The Contemporary World | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
ITECC 122 | Information Management | 2 | 1
ISPC 124 | System Analysis and Design | 2 | 1
ISPC 125 | Financial Management and Accounting (with Software Tools) | 2 | 1
ISPE 122 | IS/IT Security and Management | 3 | 0
ISPE 123 | IT Audit and Controls | 3 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GEAH 6 | Art Appreciation | 3 | 0
ISPC 131 | Business Process Management | 3 | 0
ISPC 132 | Quantitative Methods (including Modeling and Simulation) | 2 | 1
ISPC 133 | Enterprise Architecture System | 2 | 1
ISPE 131 | Customer Relation Management System (with CRM Software Tools) | 2 | 1
ITEIC 131 | Mobile Applications | 2 | 1
ISPE 132 | IS Innovations and New Technologies | 3 | 0
## 3 2nd
GESS 8 | Ethics | 3 | 0
ITECC 131 | Application Development and Emerging Technologies with AI | 2 | 1
ISPE 133 | Data Mining | 2 | 1
ISPC 134 | Capstone Project 1 | 2 | 1
ISPC 135 | IS Project Management (with Software Tools) | 2 | 1
ISPC 136 | Evaluation of Business Performance | 3 | 0
## 4 1st
GESS 13 | The Entrepreneurial Mind | 3 | 0
ISPE 141 | Business Intelligence | 3 | 0
ISPC 141 | Capstone Project 2 | 2 | 1
ISPC 142 | IS Strategy, Management and Acquisition | 3 | 0
## 4 2nd
ISPC 143 | Practicum/On-Job Training (500 hrs) | 0 | 6 | noroom
""")

add_old('BSIS', """
## 1 1st
ITE 111 | Introduction to Computing | 2 | 1
ITE 112 | Fundamentals of Programming | 2 | 1
IS 113 | IS/IT Service Management | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ITE 121 | Intermediate Programming | 2 | 1
IS 122 | Fundamentals of Information Systems | 3 | 0
IS 123 | Accounting and Financial Management | 3 | 0
GE PurCom | Purposive Communication | 3 | 0
GE Hist | Readings in the Philippine History | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ITE 211 | Data Structures and Algorithm | 2 | 1
IS 212 | Professional Issues in Information Systems | 3 | 0
IS 213 | IT Infrastructure and Network Technologies | 2 | 1
IS 214 | Organizational and Management Concepts | 3 | 0
ITE 215 | Installation of Hardware and Software | 2 | 1
GE EnviSci | Environmental Science | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ITE 221 | Information Management | 2 | 1
IS 222 | Enterprise Architecture System | 2 | 1
IS 224 | IT Audit and Controls | 3 | 0
ITE 225 | Multimedia Development and Game Development | 2 | 1
IS 223 | Customer Relationship Management | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ITE 311 | System Analysis and Design | 2 | 1
IS 312 | Business Process Management | 3 | 0
IS 313 | Quantitative Methods | 3 | 0
IS 314 | IS Innovations and New Technologies | 3 | 0
ITE 315 | Web Based Programming and Applications | 2 | 1
IS 316 | IS/IT Security and Management | 2 | 1
GE ArtApp | Art Appreciation | 3 | 0
## 3 2nd
IS 321 | Capstone Project 1 | 2 | 1
IS 322 | IS Project Management | 3 | 0
IS 323 | Evaluation of Business Performance | 3 | 0
IS 324 | Data Mining | 2 | 1
ITE 325 | Application Development and Emerging Technologies | 2 | 1
GE Eth | Ethics | 3 | 0
## 4 1st
IS 411 | Capstone Project 2 | 2 | 1
IS 412 | IS Strategy, Management and Acquisition | 3 | 0
IS 413 | Business Intelligence | 3 | 0
## 4 2nd
IS 421 | Practicum/On-Job Training (500 hrs) | 0 | 6 | noroom
""")

# ============================================================================ CBT

# BSHM — CMO 62 s. 2017, effective A.Y. 2026-2027. ABM 1 only for non-ABM senior high graduates.
add('BSHM', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
ABM 1 | Fundamentals of Accounting (non-ABM graduates only) | 3 | 0
THC 111 | Risk Management as Applied to Safety, Security and Sanitation | 3 | 0
THC 112 | Macro Perspective in Tourism and Hospitality | 3 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
HPC 111 | Kitchen Essentials and Basic Food Preparation | 2 | 2
THC 113 | Tourism and Hospitality Marketing | 3 | 0
THC 114 | Micro Perspective of Tourism and Hospitality | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 8 | Ethics | 3 | 0
HPC 122 | Fundamentals in Food Service Operation | 2 | 2
HPC 123 | Supply Chain Management in Hospitality Industry | 3 | 0
HPC 124 | Fundamentals in Lodging Operation | 2 | 2
THC 125 | Legal Aspects with Labor Education in Tourism and Hospitality | 3 | 0
THC 126 | Quality Service Management in Tourism and Hospitality | 3 | 0
THC 127 | Philippine Culture and Tourism Geography | 3 | 0
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESTM 7 | Science, Technology and Society | 3 | 0
HPC 125 | Applied Business Tools and Technologies | 2 | 2
FOLA 1a | Foreign Language 1 (Basic) | 3 | 0
HMPE 121 | Bar and Beverage Management with Lab | 2 | 2
THC 128 | Entrepreneurship in Tourism and Hospitality | 3 | 0
BMEC 121 | Operation Management | 3 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 9 | Life and Works of Rizal | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
BMEC 132 | Strategic Management and Total Quality Management | 3 | 0
HPC 136 | Introduction to Meetings, Incentives, Conference and Events Management (MICE) | 2 | 2
FOLA 1b | Foreign Language 2 (Advanced) | 3 | 0
HMPE 132 | Front Office Operations | 2 | 2
HMPE 133 | Philippine Regional Cuisine with Halal Cookery | 1 | 3
## 3 2nd
GESS 12 | Gender and Society | 3 | 0
GESTM 13 | Living in the IT Era | 3 | 0
THC 139 | Multicultural Diversity to Workplace for the Tourism and Hospitality Professional | 3 | 0
HPC 137 | Research in Hospitality 1 | 3 | 0
HMPE 134 | Asian Cuisine | 1 | 3
HMPE 135 | Baking and Pastry | 1 | 3
## 4 1st
THC 140 | Professional Development and Applied Ethics | 3 | 0
HPC 148 | Ergonomics and Facilities Planning for the Hospitality Industry | 2 | 1
HPC 149 | Research in Hospitality 2 | 3 | 0
## 4 2nd
HPC 140 | Practicum (800 hrs) | 0 | 8 | noroom
""")

add_old('BSHM', """
## 1 1st
GE Ethics | Ethics | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
ABM Acctng | Fundamentals of Accounting (non-ABM graduates only) | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE ConWorld | The Contemporary World | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
HPC 1201 | Kitchen Essentials and Basic Food Preparation | 3 | 0
THC RM | Risk Management as Applied to Safety, Security and Sanitation | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE GenSoc | Gender and Society | 3 | 0
HPC 2102 | Fundamentals in Food Service Operation | 1 | 3
THC MA | Macro Perspective in Tourism and Hospitality | 3 | 0
THC PD | Professional Development and Applied Ethics | 3 | 0
THC QM | Quality Service Management in Tourism and Hospitality | 3 | 0
THC PT | Philippine Culture and Tourism Geography | 3 | 0
BMEC 2101 | Operation Management | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
THC MI | Micro Perspective of Tourism and Hospitality | 3 | 0
HPC 2203 | Fundamentals in Lodging Operation | 1 | 3
HPC 2204 | Applied Business Tools and Technologies | 1 | 2
HPC 2205 | Foreign Language 1 (Basic) | 3 | 0
HMPE 2201 | Bar and Beverage Management with Lab | 1 | 3
BMEC 2202 | Strategic Management and Total Quality Management | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
THC LA | Legal Aspects in Tourism and Hospitality | 3 | 0
THC EN | Entrepreneurship in Tourism and Hospitality | 3 | 0
HPC 3106 | Introduction to Meetings, Incentives, Conference and Events Management (MICE) | 1 | 2
HPC 3107 | Foreign Language 2 (Advanced) | 3 | 0
HMPE 3102 | Front Office Operations | 1 | 3
HMPE 3103 | Philippine Regional Cuisine with Halal Cookery | 1 | 4
## 3 2nd
GE ArtApp | Art Appreciation | 3 | 0
THC MK | Tourism and Hospitality Marketing | 3 | 0
THC MD | Multicultural Diversity to Workplace for the Tourism and Hospitality Professional | 3 | 0
HPC 3208 | Research in Hospitality 1 | 3 | 0
HMPE 3204 | Asian Cuisine | 1 | 4
HMPE 3205 | Bread and Pastry | 1 | 4
## 4 1st
HPC 4109 | Supply Chain Management in Hospitality Industry | 3 | 0
HPC 4110 | Ergonomics and Facilities Planning for the Hospitality Industry | 1 | 2
HPC 4111 | Research in Hospitality 2 | 3 | 0
## 4 2nd
HM Practicum | Practicum (800 hrs) | 0 | 8 | noroom
""")

# BSTM — CMO 62 s. 2017, effective A.Y. 2026-2027.
add('BSTM', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
ABM 1 | Fundamentals of Accounting (non-ABM graduates only) | 3 | 0
THC 112 | Macro Perspective of Tourism and Hospitality | 3 | 0
THC 127 | Philippine Culture and Tourism Geography | 3 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESS 8 | Ethics | 3 | 0
TPC 111 | Global Culture and Tourism Geography | 3 | 0
THC 111 | Risk Management as Applied to Safety, Security and Sanitation | 3 | 0
THC 113 | Tourism and Hospitality Marketing | 3 | 0
THC 114 | Micro Perspective of Tourism and Hospitality | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 2 | Readings in Philippine History | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GESTM 13 | Living in the IT Era | 3 | 0
TMPE 121 | Fundamentals of Hospitality Services Operation | 1 | 2
BMEC 121 | Operation Management | 3 | 0
TPC 122 | Sustainable Tourism | 3 | 0
THC 125 | Legal Aspects with Labor Education in Tourism and Hospitality | 3 | 0
THC 126 | Quality Service Management in Tourism and Hospitality | 3 | 0
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESTM 11 | Environmental Science | 3 | 0
GESS 12 | Gender and Society | 3 | 0
FOLA 1a | Foreign Language 1a | 3 | 0
TPC 123 | Transportation Management | 3 | 0
TPC 124 | Tourism Policy Planning and Development | 2 | 1
TPC 125 | Applied Business Tools and Technology in Tourism | 2 | 1
THC 128 | Entrepreneurship in Tourism and Hospitality | 3 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
FOLA 1b | Foreign Language 1b | 3 | 0
TMPE 132 | Tour Guiding | 2 | 1
TMPE 133 | Tourism Product Development | 2 | 1
TMPE 134 | Leisure and Recreation Management | 2 | 1
TPC 136 | Tour and Travel Management | 2 | 1
TPC 137 | Introduction to Meetings, Incentives, Conferences and Exhibits (MICE) | 1 | 3
## 3 2nd
TMPE 135 | Gastronomy Tourism | 2 | 1
TMPE 136 | Front Office Services and Procedures | 1 | 3
TPC 138 | Research in Tourism 1 | 3 | 0
THC 139 | Multicultural Diversity in the Workplace for Tourism and Hospitality Professional | 3 | 0
## 4 1st
BMEC 132 | Strategic Management and Total Quality Management | 3 | 0
TPC 139 | Research in Tourism 2 | 3 | 0
THC 140 | Professional Development and Applied Ethics | 3 | 0
## 4 2nd
TPC 140 | Practicum (800 hrs) | 0 | 8 | noroom
""")

add_old('BSTM', """
## 1 1st
GE Ethics | Ethics | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
THC MA | Macro Perspective of Tourism and Hospitality | 3 | 0
THC PT | Philippine Culture and Tourism Geography | 3 | 0
ABM Acctng | Fundamentals of Accounting (non-ABM graduates only) | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE Math | Mathematics in the Modern World | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE GenSoc | Gender and Society | 3 | 0
TPC 1201 | Global Culture and Tourism Geography | 3 | 0
THC MI | Micro Perspective of Tourism and Hospitality | 3 | 0
THC RM | Risk Management as Applied to Safety, Security and Sanitation | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE LITE | Living in the IT Era | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
THC MD | Multicultural Diversity in the Workplace for Tourism and Hospitality Professional | 3 | 0
TPC 2102 | Sustainable Tourism | 3 | 0
THC LA | Legal Aspects in Tourism and Hospitality | 3 | 0
THC MK | Tourism and Hospitality Marketing | 3 | 0
THC QM | Quality Service Management in Tourism and Hospitality | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GE EnviSci | Environmental Science | 3 | 0
THC EN | Entrepreneurship in Tourism and Hospitality | 3 | 0
BMEC 1 | Operation Management | 3 | 0
TPC 2203 | Tourism Policy Planning and Development | 3 | 0
TPC 2204 | Applied Business Tools and Technology in Tourism | 2 | 1
TPC 2205 | Foreign Language 1 (Basic) | 3 | 0
TMPE 2201 | Leisure and Recreation Management | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GE STS | Science, Technology and Society | 3 | 0
TPC 3106 | Tour and Travel Management | 2 | 1
TPC 3107 | Introduction to Meetings, Incentives, Conferences and Exhibits (MICE) | 1 | 2
THC PD | Professional Development and Applied Ethics | 3 | 0
TPC 3108 | Foreign Language 2 | 3 | 0
TMPE 3102 | Front Office Services and Procedures | 1 | 3
TMPE 3103 | Tourism Product Development | 3 | 0
TMPE 3104 | Travel Writing and Photography | 3 | 0
## 3 2nd
GE Rizal | Life and Works of Rizal | 3 | 0
TMPE 3205 | Tour Guiding | 2 | 1
TPC 3209 | Transportation Management | 3 | 0
TPC 3210 | Research in Tourism 1 | 3 | 0
## 4 1st
BMEC 2 | Strategic Management and Total Quality Management | 3 | 0
TPC 4111 | Research in Tourism 2 | 3 | 0
## 4 2nd
TM Practicum | Tourism Practicum (800 hrs) | 0 | 8 | noroom
""")

# BIndTech majors — CMO 13 s. 2023, effective A.Y. 2026-2027. Formerly "BSIT (Industrial Technology)" majors.
add('BIndTech-AT', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
ID 1 | Industrial Drawing | 1 | 1
ES 12 | Basic Occupational Health and Safety | 3 | 0
AT 111 | Physics for Industrial Technologist | 2 | 1
AT 112 | Fundamentals of Automotive Technology | 3 | 0
AT 113 | Automotive Electrical System | 2 | 1
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 5 | Purposive Communication | 3 | 0
CHEM 2 | Chemistry for Industrial Technologist | 2 | 1
MATH 2 | Comprehensive Mathematics | 5 | 0
ITE 1 | Introduction to Information Technology | 2 | 1
AT 116 | Automotive Electronics | 2 | 1
AT 117 | Small Engine Repair and Motorcycle Servicing | 2 | 1
AT 118 | Automotive CAD | 1 | 1
PATHFIT 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
ITECC 112 | Computer Programming | 2 | 1
AT 121 | Car Care Servicing, Emission Control and Tune-up | 2 | 1
AT 122 | Body Repair and Painting | 2 | 1
AT 123 | Power Train and Conversion System | 2 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
PSYCH 10 | Industrial Psychology | 3 | 0
AT 126 | Engine Overhauling and Performance Testing | 2 | 1
AT 127 | Hybrid and Electric Vehicle | 2 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 15 | Labor Education | 3 | 0
FOLA 1a | Foreign Language | 3 | 0
MGMT 1 | Materials Technology Management | 3 | 0
MGMT 2 | Quality Control and Assurance | 3 | 0
AT 131 | Automotive LPG System | 2 | 1
AT 132 | Automotive Air Conditioning | 2 | 1
AT 133 | Body Management and Under-chassis Electronic | 2 | 1
AT 134 | Project Study 1 with Intellectual Property Rights | 2 | 1
## 3 2nd
GESTM 11 | Environmental Science | 3 | 0
GESS 14 | Peace Education | 3 | 0
TECHNO 99 | Technopreneurship | 3 | 0
MGMT 3 | Industrial Organization and Management | 3 | 0
MGMT 4 | Production Management | 3 | 0
AT 136 | Driving Education | 2 | 1
AT 137 | Electronics Engine Management Control System | 2 | 1
AT 138 | Project Study 2 | 2 | 1
## 4 1st
AT 141 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
AT 146 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

add_old('BIndTech-AT', """
## 1 1st
AT 111 | Fundamentals of Automotive Technology | 3 | 0
AT 112 | Automotive Electrical System | 2 | 1
OHS | Occupational Health and Safety | 3 | 0
Chem | Chemistry for Industrial Technologist | 2 | 1
ID | Industrial Drawing | 1 | 1
GE USelf | Understanding the Self | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
AT 121 | Automotive Electronics | 2 | 1
AT 122 | Small Engine Repair and Motorcycle Servicing | 2 | 1
AT 123 | Automotive CAD | 1 | 1
Intro to IT | Introduction to Information Technology | 2 | 1
Math | Comprehensive Mathematics | 5 | 0
GE PurComm | Purposive Communication | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
AT 211 | Car Care Servicing, Emission Control and Tune-up | 2 | 1
AT 212 | Body Repair and Painting | 2 | 1
AT 213 | Power Train and Conversion System | 2 | 1
Comp Prog | Computer Programming | 2 | 1
Physics | Physics for Industrial Technologist | 2 | 1
GE ConWorld | The Contemporary World | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
AT 221 | Engine Overhauling and Performance Testing | 2 | 1
AT 222 | Hybrid and Electric Vehicle | 2 | 1
GE Ethics | Ethics | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
MaTech Mngt | Materials Technology Management | 3 | 0
QCA | Quality Control and Assurance | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
AT 311 | Automotive LPG System | 2 | 1
AT 312 | Automotive Air Conditioning | 2 | 1
AT 313 | Body Management and Under-chassis Electronic Control System | 2 | 1
PS 1 with IPR | Project Study 1 with Intellectual Property Rights | 2 | 1
IOM | Industrial Organization and Management | 3 | 0
Psych | Industrial Psychology | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
LC | Labor Code | 3 | 0
## 3 2nd
AT 321 | Driving Education | 2 | 1
AT 322 | Electronics Engine Management Control System | 3 | 0
PS 2 | Project Study 2 | 2 | 1
Techno | Technopreneurship | 3 | 0
Prod Mngt | Production Management | 3 | 0
FOLA | Foreign Language | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE PEEco | People and the Earth's Ecosystem | 3 | 0
## 4 1st
SIP 1 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
SIP 2 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

# BIndTech-ELT — printed lec sub-totals of 2-2 (19) and 3-2 (8) are typos; units match the rows.
add('BIndTech-ELT', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
ID 1 | Industrial Drawing | 1 | 1
PHYS 2 | Physics for Industrial Technologists | 2 | 1
ES 12 | Basic Occupational Safety and Health | 3 | 0
ELT 111 | Electricity and Electronics Principles | 1 | 1
ELT 112 | DC Circuits | 1 | 1
ELT 113 | Shop Processes, Tools and Equipment | 1 | 1
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 2 | Readings in the Philippine History | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
ITE 1 | Introduction to Information Technology | 2 | 1
CHEM 2 | Chemistry for Industrial Technologist | 2 | 1
MATH 2 | Comprehensive Math | 5 | 0
ELT 116 | AC Circuits | 2 | 1
ELT 117 | Philippine Electrical Code | 2 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESS 8 | Ethics | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 15 | Labor Education | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
ELT 121 | Residential Wiring Systems | 1 | 2
ELT 122 | Electrical Machines | 1 | 2
ELT 123 | Power Production and Management System | 1 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GEAH 6 | Art Appreciation | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
GESS 14 | Peace Education | 3 | 0
FOLA 1a | Foreign Language 1a | 3 | 0
PSYCH 10 | Industrial Psychology | 3 | 0
ELT 126 | Industrial Wiring Systems | 1 | 2
ELT 127 | Industrial Motor Controllers | 2 | 1
ELT 128 | Transmission and Distribution Systems | 2 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
MGMT 1 | Material Technology Management | 3 | 0
MGMT 2 | Quality Control and Assurance | 3 | 0
TECHNO 99 | Technopreneurship | 3 | 0
ITECC 112 | Computer Programming | 2 | 1
ELT 131 | Logic Circuits | 1 | 1
ELT 132 | Electrical CAD | 1 | 1
ELT 133 | Electrical Instruments and Measurements | 2 | 1
ELT 198 | Project Study 1 with IPR | 3 | 0
## 3 2nd
MGMT 3 | Industrial Organization and Management | 3 | 0
MGMT 4 | Production Management | 3 | 0
ELT 136 | Programmable Logic Controller | 2 | 1
ELT 137 | Instrumentation and Processes Control | 2 | 1
ELT 138 | Electro-Pneumatic Systems | 2 | 1
ELT 199 | Project Study 2 | 2 | 1
## 4 1st
ELT 141 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
ELT 146 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

# Old BIndTech-ELT: a few rows print lab HOURS (3) where the unit totals show 1 lab unit; recorded as 1.
add_old('BIndTech-ELT', """
## 1 1st
ELT 111 | Electricity and Electronics Principles | 1 | 1
ELT 112 | DC Circuits | 1 | 1
ELT 113 | Shop Processes, Tools and Equipment | 1 | 1
OSH | Occupational Safety and Health | 3 | 0
GE PurCom | Purposive Communication | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
Chem | Chemistry for Industrial Technologist | 2 | 1
ID | Industrial Drawing | 1 | 1
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ELT 121 | AC Circuits | 2 | 1
ELT 122 | Philippine Electrical Code | 2 | 0
ELT 123 | Electrical Instruments and Measurements | 2 | 1
GE Hist | Readings in Philippine History | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE USelf | Understanding the Self | 3 | 0
Intro to IT | Introduction to Information Technology | 2 | 1
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ELT 211 | Residential Wiring Systems | 1 | 2
ELT 212 | Industrial Motor Controllers | 1 | 1
ELT 213 | Electrical Machines | 1 | 2
Math | Comprehensive Math | 5 | 0
GE ConWorld | The Contemporary World | 3 | 0
Psych | Industrial Psychology | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
GE PEEco | People and the Earth's Ecosystem | 3 | 0
## 2 2nd
ELT 221 | Logic Circuits | 1 | 1
ELT 222 | Power Production and Management Systems | 1 | 1
ELT 223 | Industrial Wiring Systems | 1 | 2
Physics | Physics for Industrial Technologist | 2 | 1
Comp Prog | Computer Programming | 2 | 1
FOLA | Foreign Language | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
Techno | Technopreneurship | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ELT 311 | Transmission and Distribution Systems | 2 | 1
ELT 312 | Programmable Logic Controllers | 2 | 1
ELT CAD | Electrical Computer Aided Design | 1 | 1
GE ArtApp | Art Appreciation | 3 | 0
GE Ethics | Ethics | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
MaTech Mngt | Materials Technology Management | 3 | 0
PS1 w/ IPR | Project Study 1 with Intellectual Property Rights | 2 | 1
GE Entrep | The Entrepreneurial Mind | 3 | 0
## 3 2nd
ELT 321 | Instrumentation and Process Control | 2 | 1
ELT 322 | Electro-Pneumatic Systems | 2 | 1
LC | Labor Code | 3 | 0
QCA | Quality Control and Assurance | 3 | 0
PS 2 | Project Study 2 | 2 | 1
IOM | Industrial Organization and Management | 3 | 0
Prod Mngt | Production Management | 3 | 0
## 4 1st
ELT 411 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
ELT 421 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

add('BIndTech-ELX', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
ES 12 | Basic Occupational Health and Safety | 3 | 0
ELX 111 | Electronics Devices 1 | 3 | 2
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
CHEM 2 | Chemistry for Industrial Technologist | 2 | 1
MATH 2 | Comprehensive Math | 5 | 0
ID 1 | Industrial Drawing | 1 | 1
ITE 1 | Introduction to Information Technology | 2 | 1
ELX 116 | Electronics Devices 2 | 2 | 1
ELX 117 | Electronics Communication 1 | 2 | 1
ELX 118 | Electronics CAD | 1 | 1
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESTM 12 | People and the Earth's Ecosystem | 3 | 0
GESS 14 | Peace Education | 3 | 0
PHYS 2 | Physics for Industrial Technologists | 2 | 1
MGMT 1 | Materials Technology Management | 3 | 0
ITECC 112 | Computer Programming | 2 | 1
ELX 121 | Electronics Communication 2 | 2 | 1
ELX 122 | Digital Electronics | 2 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
MGMT 2 | Quality Control and Assurance | 3 | 0
ELX 126 | Instrumentation and Process Control | 2 | 1
ELX 127 | Sensor Technology | 2 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GEAH 6 | Art Appreciation | 3 | 0
MGMT 3 | Industrial Organization and Management | 3 | 0
PSYCH 10 | Industrial Psychology | 3 | 0
ELX 131 | Multimedia Systems | 2 | 1
ELX 132 | Industrial Electronics | 2 | 1
ELX 133 | Electro-Pneumatic Systems | 2 | 1
ELX 134 | Project Study 1 with Intellectual Property Rights | 2 | 1
## 3 2nd
GESS 15 | Labor Education | 3 | 0
FOLA 1a | Foreign Language 1a | 3 | 0
MGMT 4 | Production Management | 3 | 0
TECHNO 99 | Technopreneurship | 3 | 0
ELX 136 | Programmable Controllers | 2 | 1
ELX 137 | Industrial Robotics | 2 | 1
ELX 138 | Electronics Laws and Standards | 3 | 0
ELX 139 | Project Study 2 | 2 | 1
## 4 1st
ELX 141 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
ELX 146 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

add_old('BIndTech-ELX', """
## 1 1st
ELX 111 | Electronic Devices 1 | 3 | 2
OHS | Occupational Health and Safety | 3 | 0
Chem | Chemistry for Industrial Technologist | 2 | 1
ID | Industrial Drawing | 1 | 1
GE Hist | Readings in Philippine History | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ELX 121 | Electronic Devices 2 | 2 | 1
ELX 122 | Electronic Communications 1 | 2 | 1
ELX 123 | Electronics CAD | 1 | 1
Intro to IT | Introduction to Information Technology | 2 | 1
Math | Comprehensive Mathematics | 5 | 0
GE USelf | Understanding the Self | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ELX 211 | Electronic Communications 2 | 2 | 1
ELX 212 | Digital Electronics | 2 | 1
Comp Prog | Computer Programming | 2 | 1
Physics | Physics for Industrial Technologist | 2 | 1
GE PurComm | Purposive Communication | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE PEEco | People and the Earth's Ecosystem | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ELX 221 | Instrumentation and Process Control | 2 | 1
ELX 222 | Sensor Technology | 2 | 1
GE ArtApp | Art Appreciation | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE Eth | Ethics | 3 | 0
MaTech Mngt | Materials Technology Management | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ELX 311 | Multimedia Systems | 2 | 1
ELX 312 | Industrial Electronics | 2 | 1
ELX 313 | Electro-Pneumatic Systems | 2 | 1
PS1 w/ IPR | Project Study 1 with Intellectual Property Rights | 2 | 1
IOM | Industrial Organization and Management | 3 | 0
Psych | Industrial Psychology | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
QCA | Quality Control and Assurance | 3 | 0
## 3 2nd
ELX 321 | Programmable Controllers | 2 | 1
ELX 322 | Industrial Robotics | 2 | 1
ELX 323 | Electronic Laws and Standards | 3 | 0
PS2 | Project Study 2 | 2 | 1
Techno | Technopreneurship | 3 | 0
Prod Mngt | Production Management | 3 | 0
FOLA | Foreign Language | 3 | 0
LC | Labor Code | 3 | 0
## 4 1st
ELX 401 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
ELX 402 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

# BIndTech-ADT — ID 1 prints lab 3 but 2 units (1 lec + 1 lab unit, per the unit sub-total). Truncated titles of
# ADT 116 / ADT 126 completed.
add('BIndTech-ADT', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
PHYS 2 | Physics for Industrial Technologists | 2 | 1
ES 12 | Basic Occupational Safety and Health | 3 | 0
ID 1 | Industrial Drawing | 1 | 1
ADT 112 | Fundamentals of Mechanical Drafting with CAD | 2 | 3
ADT 113 | Visual Technique 1 | 1 | 2
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 5 | Purposive Communication | 3 | 0
CHEM 2 | Chemistry for Industrial Technologists | 2 | 1
MATH 2 | Comprehensive Mathematics | 5 | 0
ITE 1 | Introduction to Information Technology | 2 | 1
ADT 116 | Principles of Design, Furniture Designs and Theories of Architecture | 2 | 3
ADT 117 | Visual Technique 2 | 1 | 2
PATHFIT 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
ITECC 112 | Computer Programming | 2 | 1
ADT 121 | Architectural and Structural Drafting with CAD | 2 | 3
ADT 122 | Basic CAD 2D and 3D Modelling | 1 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GEAH 6 | Art Appreciation | 3 | 0
FOLA 1a | Foreign Language 1a | 3 | 0
TECHNO 99 | Technopreneurship | 3 | 0
ADT 126 | Electrical, Mechanical and Plumbing Drafting Design with CAD | 2 | 3
ADT 127 | Photo Editing and Graphics Design | 1 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 15 | Labor Education | 3 | 0
PSYCH 10 | Industrial Psychology | 3 | 0
MGMT 1 | Materials Technology Management | 3 | 0
MGMT 2 | Quality Control and Assurance | 3 | 0
ADT 131 | Advance Architectural and Structural Drafting with CAD | 2 | 3
ADT 132 | CADD Rendering with CAD and Miniature Modelling | 1 | 1
ADT 198 | Project Study 1 with Intellectual Property Rights | 2 | 1
## 3 2nd
GESS 2 | Readings in the Philippine History | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
GESS 14 | Peace Education | 3 | 0
MGMT 3 | Industrial Organization and Management | 3 | 0
MGMT 4 | Production Management | 3 | 0
ADT 136 | Advanced Electrical, Mechanical and Plumbing Drafting | 2 | 3
ADT 137 | Walkthrough Animation and Presentation | 1 | 1
ADT 199 | Project Study 2 | 2 | 1
## 4 1st
ADT 141 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
ADT 146 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

add_old('BIndTech-ADT', """
## 1 1st
ADT 111 | Fundamentals of Mechanical Drafting with CAD | 2 | 3
ADT 112 | Visual Techniques 1 | 1 | 2
OHS | Occupational Health and Safety | 3 | 0
Chem | Chemistry for Industrial Technologist | 2 | 1
GE USelf | Understanding the Self | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ADT 121 | Principles of Design, Furniture Design and Theories of Architectural Drafting with CAD | 2 | 3
ADT 122 | Visual Techniques 2 | 1 | 2
Info Tech | Introduction to Information Technology | 2 | 1
Math | Comprehensive Mathematics | 5 | 0
GE STS | Science, Technology and Society | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ADT 211 | Architectural and Structural Drafting with CAD | 2 | 3
ADT 212 | Basic CAD 2D and 3D Modelling | 1 | 1
Comp Prog | Computer Programming | 2 | 1
Physics | Physics for Industrial Technologist | 2 | 1
GE PurComm | Purposive Communication | 3 | 0
GE EnviSci | Environmental Science | 3 | 0
GE Eth | Ethics | 3 | 0
PATHFit 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ADT 221 | Electrical, Mechanical and Plumbing Drafting Design with CAD | 2 | 3
ADT 222 | Photo Editing and Graphics Design | 1 | 1
GE ArtApp | Art Appreciation | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
MaTech Mngt | Materials Technology Management | 3 | 0
QCA | Quality Control and Assurance | 3 | 0
PATHFit 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ADT 311 | Advance Architectural and Structural Drafting with CAD | 2 | 3
ADT 312 | CADD Rendering with CAD | 1 | 1
PS 1 with IPR | Project Study 1 with Intellectual Property Rights | 2 | 1
IOM | Industrial Organization and Management | 3 | 0
Psych | Industrial Psychology | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
LC | Labor Code | 3 | 0
Techno | Technopreneurship | 3 | 0
## 3 2nd
ADT 321 | Advanced Electrical, Mechanical and Plumbing Drafting Design with CAD | 2 | 3
ADT 322 | Walkthrough Animation and Presentation | 1 | 1
PS 2 | Project Study 2 | 2 | 1
GE PEEco | People and the Earth's Ecosystem | 3 | 0
Prod Mngt | Production Management | 3 | 0
FOLA | Foreign Language | 3 | 0
MGNT 1 | Human Behavior in Industrial Organization | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
## 4 1st
ADT 411 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
ADT 412 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

add('BIndTech-MT', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
ID 1 | Industrial Drawing | 1 | 1
PHYS 2 | Physics for Industrial Technologists | 2 | 1
ES 12 | Basic Occupational Safety and Health | 3 | 0
MT 112 | Dimensional Metrology | 3 | 0
MT 113 | Benchwork and Processes | 2 | 1
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
CHEM 2 | Chemistry for Industrial Technologists | 2 | 1
MATH 2 | Comprehensive Mathematics | 5 | 0
ITE 1 | Introduction to Information Technology | 2 | 1
MT 116 | Basic Arc and Gas Welding Technology | 2 | 1
MT 117 | Drilling Machine and Processes | 2 | 1
MT 118 | Lathework and Related Processes | 2 | 1
MT 119 | Mechanical CAD | 1 | 1
PATHFIT 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
TECHNO 99 | Technopreneurship | 3 | 0
MT 121 | Metallurgy and Heat Treatment | 2 | 1
MT 122 | Milling Machine and Processes | 2 | 1
MT 123 | Grinding Machine and Processes | 2 | 1
MT 124 | Geometrical Dimensioning, Tolerance in CAD Application | 2 | 1
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESS 14 | Peace Education | 3 | 0
PSYCH 10 | Industrial Psychology | 3 | 0
MT 126 | Basic CNC (Lathe) | 2 | 1
MT 127 | Pneumatics and Hydraulics | 2 | 1
MT 128 | Tool and Die Making | 2 | 2
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 15 | Labor Education | 3 | 0
MGMT 1 | Material Technology Management | 3 | 0
MGMT 2 | Quality Control and Assurance | 3 | 0
ITECC 112 | Computer Programming / Fundamentals of Programming | 2 | 1
MT 131 | Basic CNC (Milling) | 2 | 1
MT 198 | Project Study 1 with Intellectual Property Rights | 2 | 1
## 3 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
FOLA 1a | Foreign Language 1a | 3 | 0
MGMT 3 | Industrial Organization and Management | 3 | 0
MGMT 4 | Production Management | 3 | 0
MT 136 | CAD/CAM, CNC Programming, and Machining | 2 | 1
MT 199 | Project Study 2 | 2 | 1
## 4 1st
MT 141 | Student Internship Program 1 | 0 | 6 | noroom
## 4 2nd
MT 146 | Student Internship Program 2 | 0 | 6 | noroom
""")

add_old('BIndTech-MT', """
## 1 1st
MT 111 | Benchwork, Basic Welding and Mechanical Metrology | 2 | 3
OSH | Occupational Health and Safety | 3 | 0
Chem | Chemistry for Industrial Technologist | 2 | 1
ID | Industrial Drawing | 1 | 1
GE Uself | Understanding the Self | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
MT 121 | Lathework and Related Processes | 2 | 3
MT 122 | Mechanical CAD | 1 | 1
Info Tech | Introduction to Information Technology | 2 | 1
Math | Comprehensive Mathematics | 5 | 0
GE PurCom | Purposive Communication | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
MT 211 | Millingwork and Related Processes | 2 | 3
Com Prog | Computer Programming | 2 | 1
Physics | Physics for Industrial Technologist | 2 | 1
GE Entrep | Entrepreneurial Mind | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE Ethics | Ethics | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
MT 221 | Grinding and Heat Treatment | 3 | 4
GE Art App | Art Appreciation | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
MaTech Mngt. | Materials Technology Management | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
MT 311 | CNC Programming and Machining | 3 | 4
MT 312 | Pneumatics and Hydraulics | 3 | 0
PS 1 with IPR | Project Study 1 with Intellectual Property Rights | 2 | 1
IOM | Industrial Organization and Management | 3 | 0
Psych | Industrial Psychology | 3 | 0
LC | Labor Code | 3 | 0
GE PEEco | People and Earth's Ecosystem | 3 | 0
## 3 2nd
MT 321 | Tool and Die Making | 3 | 4
PS 2 | Project Study 2 | 2 | 1
Techno | Technopreneurship | 3 | 0
Prod. Mngt | Production Management | 3 | 0
FOLA | Foreign Language | 3 | 0
QCA | Quality Control and Assurance | 3 | 0
GE Envi Sci. | Environmental Science | 3 | 0
## 4 1st
SIP 1 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
SIP 2 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

# HVACR 111/121/126/131 titles are cut off in the printed prospectus; completed from the 2022 curriculum.
add('BIndTech-HVACR', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
PHYS 2 | Physics for Industrial Technologists | 2 | 1
ES 12 | Basic Occupational Safety and Health | 3 | 0
ID 1 | Industrial Drawing | 1 | 1
HVACR 111 | Basics, Protocols, Codes and Standards of HVACR | 2 | 1
HVACR 112 | Basic Electricity | 1 | 1
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 5 | Purposive Communication | 3 | 0
CHEM 2 | Chemistry for Industrial Technologists | 2 | 1
MATH 2 | Comprehensive Mathematics | 5 | 0
ID 11 | HVACR CAD | 1 | 1
HVACR 116 | HVACR Components, Ancillaries and Test | 2 | 3
HVACR 117 | Digital and Industrial Electronics | 2 | 1
PATHFIT 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
ITE 1 | Introduction to Information Technology | 2 | 1
HVACR 121 | HVACR Circuits, Electrical, Ducts and Reprocessing | 2 | 3
HVACR 122 | HVACR Variable Flow and New-tech | 3 | 0
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 9 | Life and Works of Rizal | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
PSYCH 10 | Industrial Psychology | 3 | 0
TECHNO 99 | Technopreneurship | 3 | 0
ITECC 112 | Computer Programming | 2 | 1
HVACR 126 | HVACR Auto/mobile, Reprocessing and Installation | 2 | 3
HVACR 127 | Circuits 1 | 1 | 1
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 15 | Labor Education | 3 | 0
FOLA 1a | Foreign Language | 3 | 0
MGMT 1 | Materials Technology and Management | 3 | 0
MGMT 2 | Quality Control and Assurance | 3 | 0
HVACR 131 | HVACR System, Installation, Trouble Shooting, Service and Repair | 2 | 3
HVACR 132 | Pneumatics, Hydraulics, and Controls | 3 | 0
HVACR 198 | Project Study with Intellectual Property Rights | 2 | 1
## 3 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GESS 14 | Peace Education | 3 | 0
MGMT 3 | Industrial Organization and Management | 3 | 0
MGMT 4 | Production Management | 3 | 0
HVACR 136 | HVACR Designs, Load Estimates, Capacity and Documentation Requirements | 2 | 3
HVACR 137 | Circuits 2 | 1 | 1
HVACR 199 | Project Study 2 | 2 | 1
## 4 1st
HVACR 141 | Student Internship Program (600 hrs) | 0 | 6 | noroom
## 4 2nd
HVACR 146 | Student Internship Program (600 hrs) | 0 | 6 | noroom
""")

add_old('BIndTech-HVACR', """
## 1 1st
HVACR 111 | Basics of HVACR | 1 | 2
HVACR 112 | Basic Electricity | 1 | 1
OSH | Occupational Safety and Health | 3 | 0
Chem | Chemistry for Industrial Technologist | 2 | 1
ID | Industrial Drawing | 1 | 1
GE Uself | Understanding the Self | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
HVACR 123 | HVACR Components, Ancillaries and Test Instruments | 2 | 3
CAD | HVACR CAD | 1 | 1
Intro to IT | Introduction to Information Technology | 2 | 1
Math | Comprehensive Mathematics | 5 | 0
GE Entrep | Entrepreneurial Mind | 3 | 0
GE PurCom | Purposive Communication | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
HVACR 211 | HVACR Circuits, Electrical, Ducts and Reprocessing | 2 | 3
HVACR 212 | Digital and Industrial Electronics | 1 | 1
Comp. Prog. | Computer Programming | 2 | 1
Physics | Physics for Industrial Technologist | 2 | 1
GE Rizal | Life and Works of Rizal | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE PEEco | People and the Earth's Ecosystem | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
HVACR 223 | HVACR Auto/mobile, Reprocessing & Installation | 2 | 3
HVACR 224 | Circuits 1 | 1 | 1
GE Art App | Art Appreciation | 3 | 0
GE Con World | The Contemporary World | 3 | 0
GE Eth | Ethics | 3 | 0
MaTech Mgnt. | Materials Technology Management | 3 | 0
QCA | Quality Control and Assurance | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
HVACR 311 | HVACR System, Installation, Trouble Shooting, Service and Repair | 2 | 3
HVACR 312 | Pneumatics and Hydraulics | 3 | 0
PS 1 with IPR | Project Study 1 with Intellectual Property Rights | 2 | 1
IOM | Industrial Organization and Management | 3 | 0
Psych | Industrial Psychology | 3 | 0
GE Hist. | Readings in Philippine History | 3 | 0
Techno | Technopreneurship | 3 | 0
## 3 2nd
HVACR 321 | HVACR Designs, Load Estimates, Capacity and Documentation Requirements | 2 | 3
HVACR 322 | Circuits 2 | 1 | 1
PS 2 | Project Study 2 | 2 | 1
Prod. Mgnt. | Production Management | 3 | 0
FOLA | Foreign Language | 3 | 0
LC | Labor Code | 3 | 0
GE Envi. Sci. | Environmental Science | 3 | 0
## 4 1st
SIP 1 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
SIP 2 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

add('BIndTech-WAFT', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
PHYS 2 | Physics for Industrial Technologists | 3 | 0
ES 12 | Basic Occupational Safety and Health | 3 | 0
ID 1 | Industrial Drawing | 2 | 0
WAFT 112 | Oxy-Acetylene Welding | 1 | 2
WAFT 113 | Welding Handtools and Measurement | 2 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 5 | Purposive Communication | 3 | 0
CHEM 2 | Chemistry for Industrial Technologists | 3 | 0
MATH 2 | Comprehensive Mathematics | 5 | 0
ITE 1 | Introduction to Information Technology | 2 | 1
WAFT 116 | Shielded Metal Arc Welding | 1 | 3
WAFT 117 | Welding Symbols and Blueprint | 1 | 2
PATHFIT 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
TECHNO 99 | Technopreneurship | 3 | 0
ITECC 112 | Computer Fundamentals and Programming/Fundamentals of Programming | 2 | 1
WAFT 121 | Machining Processes | 1 | 2
WAFT 122 | Welding Defects, Causes and Remedies | 2 | 0
WAFT 123 | Laser Welding | 1 | 2
PATHFIT 3 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GEAH 6 | Art Appreciation | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
GESS 14 | Peace Education | 3 | 0
ES 1 | Computer Aided Drafting | 2 | 0
MGMT 1 | Material Technology Management | 3 | 0
PSYCH 10 | Industrial Psychology | 3 | 0
WAFT 126 | Gas Tungsten Arc Welding | 1 | 3
WAFT 127 | Welding Codes, Standards and Certifications | 2 | 0
PATHFIT 4 | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GESS 2 | Readings in Philippine History | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
MGMT 3 | Industrial Organization and Management | 3 | 0
MGMT 4 | Production Management | 3 | 0
WAFT 131 | Gas Metal Arc Welding/Flux Cored Arc Welding | 1 | 3
WAFT 132 | Destructive and Non-Destructive Testing | 2 | 0
WAFT 133 | Resistance Welding | 3 | 0
WAFT 198 | Project Study 1 with Intellectual Property Rights | 2 | 1
## 3 2nd
GESS 15 | Labor Education | 3 | 0
FOLA 1a | Foreign Language 1a | 3 | 0
MGMT 2 | Quality Control and Assurance | 3 | 0
WAFT 136 | Pipe Fitting | 1 | 3
WAFT 137 | Plasma Arc Welding | 1 | 2
WAFT 138 | Welding Design, Fabrication and Documentation | 1 | 3
WAFT 199 | Project Study 2 | 3 | 0
## 4 1st
WAFT 141 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
WAFT 146 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

# Printed as "WAF 211/212" in the 2022 prospectus; recorded as WAFT.
add_old('BIndTech-WAFT', """
## 1 1st
WAFT 111 | Oxy-Acetylene Welding | 3 | 4
OSH | Occupational Safety and Health | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
Chem | Chemistry for Industrial Technologist | 2 | 1
ID | Industrial Drawing | 1 | 1
PE 1 (PATHFit 1) | Movement Competency Training MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
WAFT 121 | Shielded Metal Arc Welding | 3 | 4
GE Math | Mathematics in the Modern World | 3 | 0
GE USELF | Understanding the Self | 3 | 0
GE PurCom | Purposive Communication | 3 | 0
Intro to IT | Introduction to Information Technology | 2 | 1
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
WAFT 211 | Machining Processes | 2 | 1
WAFT 212 | Welding Handtools, Metrology and Symbols | 3 | 0
FOLA | Foreign Language | 3 | 0
Math | Comprehensive Math | 5 | 0
GE ComWorld | The Contemporary World | 3 | 0
GE Entrep | Entrepreneurial Mind | 3 | 0
Psych | Industrial Psychology | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
WAFT 221 | Gas Tungsten Arc Welding | 3 | 4
Physics | Physics for Industrial Technologist | 2 | 1
Comp Prog | Computer Programming | 2 | 1
GE Hist. | Readings in Philippine History | 3 | 0
GE Envi Sci | Environmental Science | 3 | 0
Techno | Technopreneurship | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
WAFT 311 | Gas Metal Arc Welding/Flux Cored Arc Welding | 3 | 4
GE Art App | Art Appreciation | 3 | 0
GE Ethics | Ethics | 3 | 0
LC | Labor Code | 3 | 0
MaTech Mngt. | Materials Technology Management | 3 | 0
PS1 w/ IPR | Project Study 1 with Intellectual Property Rights | 2 | 1
GE PEEco | People and the Earth's Ecosystem | 3 | 0
## 3 2nd
WAFT 321 | Construction Design, Fabrication and Documentation | 3 | 4
GE Rizal | Life and Works of Rizal | 3 | 0
QCA | Quality Control and Assurance | 3 | 0
PS 2 | Project Study 2 | 2 | 1
IOM Mngt. | Industrial Organization and Management | 3 | 0
Prod. Mngt. | Production Management | 3 | 0
## 4 1st
SIP 1 | Student Internship Program 1 (600 hrs) | 0 | 6 | noroom
## 4 2nd
SIP 2 | Student Internship Program 2 (600 hrs) | 0 | 6 | noroom
""")

# ============================================================================ CAS
# BSES — CMO 35 s. 2005, effective A.Y. 2026-2027. Electives printed as "ESE 131-133" / "ESE 141-142"
# (choices ESE 301-303, 401-402); recorded as ESE Elective 1-3. Thesis and OJT need no room.
add('BSES', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
BOT 1 | General Biology I (Botany) | 3 | 2
CHEM 11 | General Chemistry I (Organic Chemistry) | 3 | 2
PE 1 | PATHFit 1: Movement and Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 2 | Readings in Philippine History | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
MATH 1 | Foundation Course in Mathematics (Algebra & Trigonometry) | 3 | 0
ZOO 1 | General Biology II (Zoology) | 3 | 2
CHEM 12 | General Chemistry II (Inorganic Chemistry) | 3 | 2
PE 2 | PATHFit 2: Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 8 | Ethics | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 12 | Gender and Society | 3 | 0
MATH 11 | Calculus for Life Sciences | 4 | 0
ECOL 2 | Ecology | 3 | 2
CHEM 13 | Analytical Chemistry | 3 | 2
PE 3 | PATHFit 3: Choice of Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESS 3 | The Contemporary World | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 11 | Philippine Indigenous Communities | 3 | 0
GESTM 13 | Living in the IT Era | 3 | 0
PHYS 6 | Mechanics and Thermodynamics | 3 | 2
STAT 11 | Biostatistics | 2 | 1
PE 4 | PATHFit 4: Choice of Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
EARTHS 2 | Earth Science | 3 | 2
ESC 131 | GIS and Spatial Analysis | 2 | 1
ESC 132 | Soil and Water Science | 3 | 0
ESC 133 | Terrestrial and Aquatic Ecology | 2 | 1
EM 131 | Environmental Economics & Natural Resources Valuation | 3 | 0
ESE Elective 1 | Elective 1 | 3 | 0
## 3 2nd
ESC 134 | Wildlife and Biodiversity | 2 | 2
ESC 135 | Introduction to Systems Analysis and Environmental Modeling | 2 | 1
ESC 136 | Environmental Health and Pollution Control | 3 | 2
ESC 137 | Special Project 1 (Thesis I) | 0 | 3 | noroom
ESE Elective 2 | Elective 2 | 3 | 0
EM 132 | Environmental Ethics, Policies, and Laws | 3 | 0
## 4 1st
ESE Elective 3 | Elective 3 | 3 | 0
EM 141 | Climate Change and Climate Risk Management | 3 | 0
EM 142 | Environmental Planning and Management | 3 | 0
EM 143 | The EIA System | 3 | 0
ESC 141 | Environmental Monitoring and Standards | 3 | 2
ESC 142 | Special Project 2 (Thesis II) | 0 | 3 | noroom
## 4 2nd
ESC 143 | On-the-Job Training | 0 | 3 | noroom
""")

# Old BSES (CMO 35 s. 2005, A.Y. 2022-2023). Some printed lecture sub-totals are off (2-2, 3-2, 4-1);
# the unit totals match the rows, so the rows are used as printed.
add_old('BSES', """
## 1 1st
Chem 1 | General Chemistry I | 3 | 2
Bio 1 | General Biology I | 3 | 2
Math 1 | College and Advanced Algebra | 3 | 0
GE Envi Sci | Environmental Science | 3 | 0
GE STS | Science, Technology, and Society | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
Chem 2 | General Chemistry II | 3 | 2
Bio 2 | General Biology II | 3 | 2
Math 2 | College Trigonometry | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE LiTE | Living in the IT Era | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
Chem 3 | Analytical Chemistry | 3 | 2
Bio 3 | General Ecology | 3 | 2
Math 3 | Calculus | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Lit | Philippine Literature | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ES 1 | Population Dynamics | 3 | 0
Math 4 | Biostatistics | 3 | 0
Phys 1 | General Physics (Mechanics) | 3 | 2
GE Eth | Ethics | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE PIC | Philippine Indigenous Communities | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ESC 1 | Earth Science | 3 | 2
ES 2 | Introduction to GIS and Remote Sensing | 2 | 1
ES 3 | Wildlife and Biodiversity | 2 | 2
EM 1 | Environmental Economics & Natural Resources Valuation | 3 | 0
GE GS | Gender and Society | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
## 3 2nd
ES 4 | Introduction to Systems Analysis and Environmental Modelling | 2 | 1
ES 5 | Environmental Health and Pollution Control | 3 | 2
EM 2 | Environmental Ethics, Policies, and Laws | 3 | 0
Elect 1 | Elective 1 (Strand) | 2 | 1
Elect 2 | Elective 2 (Strand) | 2 | 1
SP 1 + OJT | Special Project 1 + OJT | 3 | 0 | noroom
## 4 1st
ES 6 | Environmental Monitoring and Standards | 3 | 2
ES 7 | Marine Science | 2 | 1
EM 3 | Soil Conservation and Management | 2 | 1
EM 4 | Environmental Planning and Management | 3 | 0
EIA | The EIA System | 3 | 0
Elect 3 | Elective 3 (Strand) | 2 | 1
## 4 2nd
SP 2 + OJT | Special Project 2 + OJT | 0 | 3 | noroom
""")

# BSMATH — CMO 48 s. 2017, effective A.Y. 2026-2027. Elective / cognate slots have no printed code.
add('BSMATH', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESS 2 | Readings in Philippine History | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
MATH 1 | Foundational Course in Mathematics | 3 | 0
BIO 1 | General Biology | 3 | 0
PATHFIT 1 | Movement and Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 3 | The Contemporary World | 3 | 0
CHEM 1 | General Chemistry 1 | 3 | 0
MATH 31 | Calculus 1 | 4 | 0
MATH 101 | Fundamental Concepts of Mathematics | 3 | 0
MATH 132 | Fundamentals of Computing 1 | 3 | 1
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESTM 7 | Science, Technology, and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
PHYS 1 | General Physics 1 | 3 | 1
MATH 32 | Calculus 2 | 4 | 0
MATH 121 | Abstract Algebra 1 | 3 | 0
MATH 123 | Linear Algebra | 3 | 0
PATHFIT 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
Free Elective 1 | Free Elective 1 | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
STAT 131 | Statistical Theory | 3 | 1
MATH 33 | Calculus 3 | 4 | 0
MATH 122 | Abstract Algebra 2 | 3 | 0
MATH 124 | Modern Geometry (Euclidean and Non-Euclidean) | 3 | 0
PATHFIT 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
Math Elective 1 | Math Elective 1 | 3 | 0
Free Elective 2 | Free Elective 2 | 3 | 0
STAT 102 | Probability | 3 | 0
MATH 40 | Differential Equations 1 | 3 | 0
MATH 111 | Advanced Calculus 1 | 3 | 0
## 3 2nd
GEAH 11 | Great Books | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
Cognate 1 | Cognate 1 | 3 | 0
MATH 114 | Complex Analysis | 3 | 0
MATH 115 | Topology | 3 | 0
MATH 134 | Numerical Analysis | 2 | 1
MATH 198 | Thesis / Special Problem 1 | 3 | 0
## 4 1st
Math Elective 2 | Math Elective 2 | 3 | 0
Math Elective 3 | Math Elective 3 | 3 | 0
Cognate 2 | Cognate 2 | 3 | 0
MATH 199 | Thesis / Special Project 2 | 3 | 0
## 4 2nd
MATH 197 | OJT/Practicum | 3 | 0 | noroom
""")

add_old('BSMATH', """
## 1 1st
GE Math | Mathematics in the Modern World | 3 | 0
GE Uself | Understanding the Self | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
Math 1 | Calculus 1 | 4 | 0
Bio 1 | General Biology | 2 | 1
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
Math A | Pre-Calculus | 3 | 0
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE ConWorld | The Contemporary World | 3 | 0
GE Envi Sci | Environmental Science | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
Math 2 | Calculus 2 | 4 | 0
Math 5 | Fundamental Concepts of Mathematics | 3 | 0
Chem 1 | General Chemistry 1 | 2 | 1
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE ArtApp | Art Appreciation | 3 | 0
GE STS | Science, Technology, and Society | 3 | 0
Math 3 | Calculus 3 | 4 | 0
Math 6 | Abstract Algebra 1 | 3 | 0
Phys 1 | General Physics 1 | 3 | 1
Lit 1 | Philippine Literature | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GE Eth | Ethics | 3 | 0
Math 7 | Advanced Calculus 1 | 3 | 0
Math 10 | Abstract Algebra 2 | 3 | 0
Math 18 | Fundamentals of Computing 1 | 2 | 1
Stat 1 | Statistical Theory | 3 | 0
FE 1 | Free Elective 1 | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
GE Entrp | The Entrepreneurial Mind | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
Math 9 | Probability | 3 | 0
Math 8 | Linear Algebra | 3 | 0
Math 11 | Differential Equations 1 | 3 | 0
ME 1 | Math Elective 1 | 3 | 0
## 3 2nd
GE G-Books | Great Books | 3 | 0
Math 14 | Numerical Analysis | 2 | 1
Thesis 1 | Thesis / Special Problem 1 | 3 | 0
C1 | Cognate 1 | 3 | 0
ME 2 | Math Elective 2 | 3 | 0
ME 3 | Math Elective 3 | 3 | 0
## 4 1st
Math 13 | Topology | 3 | 0
Math 17 | Practicum / OJT | 3 | 0 | noroom
C2 | Cognate 2 | 3 | 0
Thesis 2 | Thesis / Special Problem 2 | 3 | 0
## 4 2nd
FE 2 | Free Elective 2 | 3 | 0
Math 12 | Modern Geometry (Euclidean and Non-Euclidean) | 3 | 0
Math 16 | Complex Analysis | 3 | 0
""")

# ABEL (formerly coded ABENG in the system). CMO 24 s. 2017, effective A.Y. 2026-2027.
add('ABEL', *NEW, OLD22, """
## 1 1st
GESS 3 | The Contemporary World | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GESTM 13 | Living in the IT Era | 3 | 0
ELC 100 | Introduction to the English Language System | 3 | 0
ELC 101 | History of the English Language | 3 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 1 | Understanding the Self | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
ELC 102 | Theories of Language and Language Acquisition | 3 | 0
ELC 103 | Introduction to Language, Society and Culture | 3 | 0
ELC 104 | English Phonology and Morphology | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 2 | Readings in Philippine History | 3 | 0
GEAH 13 | Philippine Literature | 3 | 0
ELP 1 | English Language Proficiency 1 | 3 | 0
ELC 121 | English Syntax | 3 | 0
ELC 122 | Language of Literary Texts | 3 | 0
ELC 123 | Computer-Mediated Communication | 3 | 0
PATHFIT 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 11 | Great Books | 3 | 0
ELP 2 | English Language Proficiency 2 | 3 | 0
FOLA 1a | Foreign Language 1A | 3 | 0
ELC 124 | Language of Non-Literary Texts | 3 | 0
ELC 125 | Semantics of English | 3 | 0
ELC 126 | Stylistics | 3 | 0
PATHFIT 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
GEAH 6 | Art Appreciation | 3 | 0
GESTM 7 | Science, Technology, and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
FOLA 1b | Foreign Language 1B | 3 | 0
ELM 131 | Language and Journalism | 3 | 0
ELM 132 | Foundations of English Language Teaching and Learning | 3 | 0
ELM 133 | Introduction to Pragmatics | 3 | 0
## 3 2nd
FOLA 2a | Foreign Language 2A | 3 | 0
ELM 134 | Special Topics in English across the Professions | 3 | 0
ELM 135 | ELT Approaches and Methods | 3 | 0
ELM 136 | Language and Advertising | 3 | 0
ELM 137 | Translation Studies | 3 | 0
ELC 138 | Language Research 1: Methodology | 3 | 0
## 4 1st
FOLA 2b | Foreign Language 2B | 3 | 0
ELM 141 | Business Communication | 3 | 0
ELM 142 | Language of Law | 3 | 0
ELM 143 | English Language Testing and Assessment | 3 | 0
ELC 144 | English Discourse | 3 | 0
ELC 145 | Language Research 2: Thesis Writing | 3 | 0
## 4 2nd
ELC 199 | On-the-Job Training / Practice Teaching | 3 | 0 | noroom
""")

# Old ABEL (CMO 24 s. 2017, A.Y. 2022-2023). "ELS 107" is printed twice (Semantics in 2-2 and English
# Discourse in 3-2); the second is recorded as ELS 107D so the two stay separate.
add_old('ABEL', """
## 1 1st
GE 1 | Purposive Communication | 3 | 0
GE 2 | Readings in Philippine History | 3 | 0
GE 7 | The Contemporary World | 3 | 0
GE 3 | Mathematics in the Modern World | 3 | 0
GE Elective 1 | Living in the IT Era | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
ELS 103 | History of the English Language | 3 | 0
ELS 100 | Introduction to the English Language System | 3 | 0
ELS 102 | Theories of Language and Language Acquisition | 3 | 0
GE Elective 2 | Philippine Literature | 3 | 0
GE 4 | Art Appreciation | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
ELS 104 | English Phonology and Morphology | 3 | 0
ELS 105 | English Syntax | 3 | 0
ELS 139 | Business Communication | 3 | 0
GE Elective 3 | Great Books | 3 | 0
GE 5 | Understanding the Self | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
ELS 112 | Computer-mediated Communication | 3 | 0
ELS 107 | Semantics of English | 3 | 0
ELS 109 | Introduction to Language, Society and Culture | 3 | 0
ELS 108 | Stylistics | 3 | 0
FOLA 1A | Foreign Language 1A | 3 | 0
GE 8 | Science, Technology and Society | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
ELS 110 | Language of Literary Texts | 3 | 0
ELS 111 | Language of Non-Literary Texts | 3 | 0
ELS 124 | Language and Gender | 3 | 0
ELS 121 | Introduction to Pragmatics | 3 | 0
FOLA 1B | Foreign Language 1B | 3 | 0
GE 6 | Ethics | 3 | 0
## 3 2nd
ELS 133 | ELT Approaches and Methods | 3 | 0
ELS 107D | English Discourse | 3 | 0
ELS 199 | Language Research I: Methodology | 3 | 0
ELS 143 | Language and Advertising | 3 | 0
ELS 126 | Translation Studies | 3 | 0
FOLA 2A | Foreign Language 2A | 3 | 0
## 4 1st
ELS 134 | Instructional Materials Development and Evaluation | 3 | 0
ELS 135 | English Language Testing and Assessment | 3 | 0
ELS 142 | Language and Journalism | 3 | 0
ELS 146 | Language of Law | 3 | 0
ELS 200 | Language Research II: Thesis | 3 | 0
FOLA 2B | Foreign Language 2B | 3 | 0
## 4 2nd
ELP | English Language Proficiency | 3 | 0
Practicum | On-the-Job Training (OJT) and Practice Teaching | 3 | 0 | noroom
""")

# BHUMS (BHumServ) — new program, CMO 33 s. 2017, effective A.Y. 2026-2027. No older curriculum.
add('BHumServ', *NEW, None, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESS 2 | Readings in Philippine History | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
HSRV 101 | Human Services and Mental Health | 3 | 0
PATHFit 1 | Movement and Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 6 | Art Appreciation | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
HSRV 102 | Human Development and Functioning | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESTM 11 | Environmental Science | 3 | 0
GESS 14 | Peace Education | 3 | 0
HSRV 103 | Self-Development and Client Awareness | 3 | 0
HSRV 104 | Skills for Helping Professionals | 3 | 0
HSRV 120 | Values, Attitudes and Ethics in the Helping Professions | 3 | 0
EDUC 111 | The Child and Adolescent Learners and Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
HSRV 121 | Communication Skills for Human Services Professionals | 3 | 0
HSRV 122 | Program Development and Evaluation | 3 | 0
HSRV 123 | Group Process and Facilitation Skills (with lab) | 5 | 1
HSRV 131 | Understanding Human Exceptionalities and Special Populations | 3 | 0
HSRV 132 | Theories of Personality | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
HSRV 105 | Basic Statistics and Introductory Qualitative Analysis for Human Services Research | 4 | 0
HSRV 124 | Human Services Delivery Systems & Interventions (with lab) | 5 | 1
HSRV 133 | Media, Information, and AI Literacy for Helping Professionals | 3 | 0
HSRV 134 | Conducting Needs Assessment | 3 | 0
HSRV 135 | Service Culture with Labor Education | 3 | 0
HSRV 151 | Digital Tools and Data Management for Human Services | 3 | 0
## 3 2nd
HSRV 125 | Mental Health and Psychosocial Support in Emergency Settings | 3 | 0
HSRV 126 | Research Methods for Human Services | 3 | 0
HSRV 136 | Psychological Assessment | 4 | 1
HSRV 137 | Group Work with Children and Adolescents | 3 | 0
HSRV 138 | Principles of Systems Thinking | 3 | 0
## 4 1st
HSRV 127 | Thesis | 3 | 0
HSRV 139 | Fundamentals of Business Process Outsourcing | 3 | 0
HSRV 140 | Career Development and Lifelong Learning | 3 | 0
HSRV 141 | Seminar on Special Topics (Mental Health and Well-Being/Family Life/Contemporary Social Issues) | 3 | 0
HSRV 152 | Case Management in Human Services | 3 | 0
## 4 2nd
HSRV 128 | Field Experience 1 (Industry, School, or Community) (300 hrs) | 0 | 3 | noroom
HSRV 129 | Field Experience 2 (Industry, School, or Community) (300 hrs) | 0 | 3 | noroom
""")

# ============================================================================ CTE
# Field study (EDUC 130/140) and the teaching internship are held in the cooperating schools: no room.

# BEED — CMO 74 s. 2017, effective A.Y. 2026-2027. "GESS 5 Purposive Communication" recorded as GEAH 5.
add('BEED', *NEW, OLD22, """
## 1 1st
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GEAH 11 | Great Books | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
EDUC 111 | The Child and Adolescent Learners and Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
PATHFIT 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 1 | Understanding the Self | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 8 | Ethics | 3 | 0
EDUC 113 | Foundation of Special and Inclusive Education | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 2 | Readings in Philippine History | 3 | 0
EDEL 101a | Teaching Science in the Elementary Grades (Biology and Chemistry) | 3 | 0
EDEL 102a | Teaching Social Studies in the Elementary Grades (Culture and Geography) | 3 | 0
EDEL 103a | Teaching Math in the Primary Grades | 3 | 0
EDEL 105a | Edukasyong Pantahanan at Pangkabuhayan | 3 | 0
EDEL 112 | Good Manners and Right Conduct | 3 | 0
EDEL 114 | Introduction to Pre-School Education | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
PATHFIT 3 | Choice of Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESS 12 | Gender and Society | 3 | 0
EDEL 101b | Teaching Science in the Elementary Grades (Physics, Earth and Space Science) | 3 | 0
EDEL 102b | Teaching Social Studies in the Elementary Grades (Philippine History and Government) | 3 | 0
EDEL 103b | Teaching Math in the Intermediate Grades | 3 | 0
EDEL 104a | Pagtuturo ng Filipino sa Elementary (Estruktura at Gamit ng Wikang Filipino) | 3 | 0
EDEL 105b | Edukasyong Pantahanan at Pangkabuhayan with Entrepreneurship | 3 | 0
EDUC 116 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
EDUC 117 | The Teacher and the School Curriculum | 3 | 0
PATHFIT 4 | Choice of Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
EDUC 118 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
EDEL 106 | Teaching Music in the Elementary Grades | 3 | 0
EDEL 107 | Teaching Arts in the Elementary Grades | 3 | 0
EDEL 109a | Teaching English in the Elementary Grades (Language Arts) | 3 | 0
EDEL 111 | Technology for Teaching and Learning in the Elementary Grades | 3 | 0
EDEL 113a | Research in Elementary Teaching | 3 | 0
## 3 2nd
EDUC 120 | Assessment in Learning 2 | 3 | 0
EDEL 104b | Pagtuturo ng Filipino sa Elementary 2 | 3 | 0
EDEL 108 | Teaching Physical Education and Health in the Elementary Grades | 3 | 0
EDEL 109b | Teaching English in the Elementary Grades through Literature | 3 | 0
EDEL 110 | Content and Pedagogy for the Mother Tongue | 3 | 0
EDEL 113b | Research in Elementary Teaching 2 | 3 | 0
EDEL 115 | Teaching in the Multigrade Classes | 3 | 0
## 4 1st
EDUC 130 | Observations of Teaching-Learning in the Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement 1 (General Education) | 1 | 0
EDCOMP 102 | Competency Enhancement 2 (Specialization) | 1 | 0
## 4 2nd
EDCOMP 103 | Competency Enhancement 3 (Professional Education) | 1 | 0
EDUC 150 | Teaching Internship | 6 | 0 | noroom
""")

# Old CTE curricula (CMO 74/75/... s. 2017, A.Y. 2022-2023) — from the bundled CTE prospectus PDF.
add_old('BSED-ENG', """
## 1 1st
GE U-Self | Understanding the Self / Pag-unawa sa Sarili | 3 | 0
Educ 1 | The Child & Adolescent Learners & Learning Principles | 3 | 0
Educ 2 | The Teaching Profession | 3 | 0
EM 1 | Introduction to Linguistics | 3 | 0
EM 2 | Language, Culture and Society with Integration of Culture and Development | 3 | 0
EM 3 | Structures of English | 3 | 0
GE Eth | Ethics / Etika | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE Math | Mathematics in the Modern World | 3 | 0
GE Art App | Art Appreciation with Integration of Reading Visual Arts | 3 | 0
Educ 3 | Foundation of Special & Inclusive Education with Integration of Indigenous People Studies | 3 | 0
Educ 4 | Facilitating Learner-Centered Teaching | 3 | 0
EM 4 | Principles & Theories of Language Acquisition & Learning | 3 | 0
EM 5 | Mythology & Folklore | 3 | 0
EM 6 | Speech and Theater Arts | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE STS | Science, Technology, and Society | 3 | 0
GE Rizal | Life and Works of Rizal / Buhay at Kadakilaan ni Rizal | 3 | 0
GE Purcomm | Purposive Communication | 3 | 0
EM 7 | Children and Adolescent Literature | 3 | 0
EM 8 | Technical Writing | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE GenSoc | Gender and Society with Integration of Gender and Global Citizenship | 3 | 0
Educ 5 | Technology for Teaching and Learning 1 | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GE PEECO | People and the Earth Ecosystem with Integration of Ecological Waste Management | 3 | 0
GE Lite | Living in the IT Era | 3 | 0
Educ 6 | Assessment in Learning 1 | 3 | 0
Educ 7 | Building & Enhancing New Literacies Across the Curriculum | 3 | 0
EM 9 | Teaching and Assessment of Grammar | 3 | 0
EM 10 | Contemporary, Popular, and Emergent Literature | 3 | 0
EM 11 | Campus Journalism | 3 | 0
EM 12 | Survey of Philippine Literature in English | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
Elec 1 | Remedial Instruction | 3 | 0
Educ 8 | The Teacher and the School Curriculum | 3 | 0
Educ 9 | Assessment in Learning 2 | 3 | 0
EM 13 | Survey of Afro Asian Literature | 3 | 0
EM 14 | Literary Criticism | 3 | 0
EM 15 | Teaching and Assessment of the Macro Skills | 3 | 0
EM 16 | Language Programs and Policies in Multilingual Societies | 3 | 0
EM 17 | Language Education Research 1 | 3 | 0
## 3 2nd
Elec 2 | Stylistics and Discourse Analysis | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
Educ 10 | The Teacher and Community, School Culture and Organizational Leadership | 3 | 0
EM 18 | Teaching and Assessment of Literature | 3 | 0
EM 19 | Language Education Research 2 | 3 | 0
EM 20 | Language Learning Materials Development | 3 | 0
EM 21 | Survey of English and American Literature | 3 | 0
EM 22 | Technology for Teaching and Learning 2 (Technology in Secondary Language Education) | 3 | 0
## 4 1st
FS 1 | Observations of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
FS 2 | Participation and Teaching Assistantship | 3 | 0 | noroom
IC CE 1 | Competency Enhancement (GenEd) | 1 | 0
IC CE 2 | Competency Enhancement (Major) | 1 | 0
## 4 2nd
Educ 11 | Teaching Internship | 6 | 0 | noroom
IC CE 3 | Competency Enhancement (Prof Ed) | 1 | 0
""")

add_old('BSED-SCI', """
## 1 1st
GE USelf | Understanding the Self | 3 | 0
GE Hist | Readings in Philippine History / Mga Babasahin hingil sa Kasaysayan ng Pilipinas | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
GE PEEco | People and the Earth's Ecosystems | 3 | 0
Educ 1 | The Child and Adolescent Learners and Learning Principles | 3 | 0
Educ 2 | The Teaching Profession | 3 | 0
InSci | Integrated Science (New) | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program (Disaster Risk Management) | 3 | 0 | noroom
## 1 2nd
GE Math | Mathematics in the Modern World | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
Educ 3 | Foundation of Special & Inclusive Education (Integration of Indigenous Peoples Studies) | 3 | 0
Educ 4 | Facilitating Learner-Centered Teaching | 3 | 0
Chem 1 | Inorganic Chemistry (Lecture) | 3 | 0
Chem 1 L | Inorganic Chemistry (Laboratory) | 0 | 2
Physics 1 | Fluid Mechanics | 3 | 0
MSCI 1 | Environmental Science | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program (Integration of Peace Studies) | 3 | 0 | noroom
## 2 1st
GE Eth | Ethics / Etika | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
GE Rizal | Life and Works of Rizal / Buhay at Kadakilaan ni Rizal | 3 | 0
GE LITE | Living in the IT Era | 3 | 0
Educ 5 | Technology for Teaching and Learning 1 | 3 | 0
Chem 2 | Organic Chemistry (Lecture) | 3 | 0
Chem 2L | Organic Chemistry (Laboratory) | 0 | 2
Physics 2 | Thermodynamics (Lecture) | 3 | 0
Physics 2L | Thermodynamics (Laboratory) | 0 | 1
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GE GenSoc | Gender and Society | 3 | 0
Educ 6 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
Educ 7 | The Teacher and the School Curriculum | 3 | 0
MSci 3 | Technology for Teaching and Learning II (Science) | 3 | 0
Chem 3 | Analytical Chemistry (Lecture) | 3 | 0
Chem 3L | Analytical Chemistry (Laboratory) | 0 | 2
Bio 1 | Anatomy and Physiology (Lecture) | 3 | 0
Bio 1L | Anatomy and Physiology (Laboratory) | 0 | 1
MSci 2 | Earth Science | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
Educ 8 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
Educ 9 | Assessment in Learning 1 | 3 | 0
Bio 2 | Genetics (Lecture) | 3 | 0
Bio 2L | Genetics (Laboratory) | 0 | 1
Phys 3 | Electricity and Magnetism (Lecture) | 3 | 0
Phys 3L | Electricity and Magnetism (Laboratory) | 0 | 1
Chem 4 | Biochemistry | 3 | 0
MSci 4 | Meteorology | 3 | 0
MSci 5 | Astronomy | 3 | 0
MSci 6 | Research in Teaching Science 1 | 3 | 0
## 3 2nd
Educ 10 | Assessment in Learning 2 | 3 | 0
Bio 3 | Cell and Molecular Biology (Lecture) | 3 | 0
Bio 3L | Cell and Molecular Biology (Laboratory) | 0 | 1
Phys 4 | Waves and Optics (Lecture) | 3 | 0
Phys 4L | Waves and Optics (Laboratory) | 0 | 1
Bio 4 | Microbiology and Parasitology (Lecture) | 3 | 0
Bio 4L | Microbiology and Parasitology (Laboratory) | 0 | 1
MSci 7 | Research in Teaching Science 2 | 3 | 0
MSci 8 | The Teaching of Science (Teaching in the Specialized Field) | 3 | 0
Phys 5 | Modern Physics | 3 | 0
## 4 1st
FS 1 | Observations of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
FS 2 | Participation and Teaching Assistantship | 3 | 0 | noroom
IC CE 1 | Competency Enhancement 1 | 1 | 0
IC CE 2 | Competency Enhancement 2 | 1 | 0
## 4 2nd
Educ 11 | Teaching Internship | 6 | 0 | noroom
IC CE 3 | Competency Enhancement 3 | 1 | 0
""")

add_old('BPED', """
## 1 1st
PEM 1 | Philosophical and Socio-Anthropological Foundations of Physical Education and Sports | 3 | 0
PEM 2 | Anatomy and Physiology of Human Movement | 3 | 0
Educ 1 | The Child and Adolescent Learners and Learning Principles | 3 | 0
Educ 2 | The Teaching Profession | 3 | 0
GE U Self | Understanding the Self | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GECon World | The Contemporary World | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
PEM 3 | Physiology of Exercise and Physical Activity | 3 | 0
PEM 4 | Principles of Motor Control and Learning of Exercise, Sports and Dance | 3 | 0
Educ 3 | Foundation of Special and Inclusive Education | 3 | 0
Educ 4 | Facilitating Learner-Centered Teaching | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Purcom | Purposive Communication | 3 | 0
GE World Lit | World Literature | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
PEM 5 | Sports & Exercise Psychology | 3 | 0
PEM 6 | Movement Education | 3 | 0
PEM 7 | Philippine Traditional Games & Sports | 3 | 0
PEM 8 | Philippine Traditional Dance | 3 | 0
Educ 5 | Technology for Teaching & Learning 1 | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
GE LITE | Living in the IT Era | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
## 2 2nd
PEM 9 | Individual and Dual Sports (Racket Sports, Athletics, Martial Arts) | 3 | 0
PEM 10 | Curriculum & Assessment for Physical Education & Health Education | 3 | 0
PEM 11 | Swimming and Aquatics | 3 | 0
PEM 12 | International Dance and Other Forms | 3 | 0
Educ 6 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
Educ 7 | The Teacher and the School Curriculum | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE Eth | Ethics | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
PEM 13 | Drug Education, Consumer Health Education and Healthy Eating | 3 | 0
PEM 14 | Personal, Community and Environmental Health | 3 | 0
PEM 15 | Applied Motor Control and Learning of Exercise, Sports and Dance | 3 | 0
PEM 16 | Technology Application (Teaching PE & Health Education including Instructional Materials) | 3 | 0
PEM 17 | Research 1 | 3 | 0
Educ 8 | The Teacher and the Community, School Culture & Organizational Leadership | 3 | 0
Educ 9 | Assessment in Learning 1 | 3 | 0
Elect 1 | Music in the K-12 Curriculum | 3 | 0
## 3 2nd
PEM 18 | Team Sports (Soccer/Football, Basketball, Volleyball, Baseball, Softball, Non-Traditional) | 3 | 0
PEM 19 | Coordinated School Health Program | 3 | 0
PEM 20 | Process of Teaching PE & Health Education | 3 | 0
PEM 21 | Emergency Preparedness & Safety Management | 3 | 0
PEM 22 | Research 2 | 3 | 0
Educ 10 | Assessment in Learning 2 | 3 | 0
Elect 2 | Arts in the K-12 Curriculum | 3 | 0
GE GenSoc | Gender and Society | 3 | 0
## 4 1st
FS 1 | Observations of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
FS 2 | Participation and Teaching Assistantship | 3 | 0 | noroom
IC CE 1 | Competency Enhancement (Gen Ed) | 1 | 0
IC CE 2 | Competency Enhancement (Major) | 1 | 0
## 4 2nd
Educ 11 | Teaching Internship | 6 | 0 | noroom
IC CE 3 | Competency Enhancement (Prof Ed) | 1 | 0
""")

# Old BTVTED major in Food and Service Management (CMO 79 s. 2017). 1-1 prints PE 1 as 3 units and NSTP 1
# as 2 (swapped); recorded as PE 1 = 2, NSTP 1 = 3. FSM 11 (270 hrs) is printed as a third 3rd-year term:
# recorded as the 3rd-year summer.
add_old('BTVTED', """
## 1 1st
FSM 1 | Food Selection & Preparation | 2 | 1
FSM 2 | Meal Management | 2 | 1
Educ 1 | The Child and Adolescent Learners and Learning Principles | 3 | 0
Educ 2 | The Teaching Profession | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE Art App | Art Appreciation | 3 | 0
GE Envi Sci | Environmental Science | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
FSM 3 | Food and Beverage Services | 2 | 3
Educ 3 | Foundation of Special and Inclusive Education | 3 | 0
Educ 4 | Facilitating Learner-Centered Teaching: The Learner-Centered Approaches with Emphasis on Trainer's Methodology 1 | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE Pur Comm | Purposive Communication | 3 | 0
GE Eth | Ethics | 3 | 0
GE Lit | World Literature | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
FSM 4 | Advanced Baking | 2 | 3
FSM 5 | Bartending and Bar Management | 2 | 3
TLE 1 | Introduction to Industrial Arts | 3 | 0
TLE 2 | Introduction to AFA | 3 | 0
TLE 3 | Entrepreneurship | 3 | 0
TLE 4 | Teaching Common Competencies in IA | 3 | 0
Educ 5 | Technology for Teaching and Learning | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
FSM 6 | General Cookery | 2 | 3
TLE 5 | Teaching ICT as an Exploratory Course | 3 | 0
TLE 6 | Teaching Common Competencies in HE | 3 | 0
TLE 7 | Home Economics Literacy | 3 | 0
Educ 5a | Technology for Teaching and Learning 2 (TLE) | 3 | 0
Educ 6 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
Educ 7 | The Teacher and the Curriculum Development and Evaluation with Emphasis in Trainers Methodology 1 | 3 | 0
GE Con World | The Contemporary World | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
FSM 7 | Food Processing, Packaging and Labeling | 2 | 3
FSM 8 | International Cuisine and Techniques | 2 | 3
TLE 8 | Teaching Common Competencies in ICT | 3 | 0
TLE 9 | Teaching Common Competencies in AFA | 3 | 0
Educ 8 | The Teacher and the Community, School Culture and Organizational Leadership with Focus on the Philippine TVET System | 3 | 0
Educ 9 | Assessment in Learning 1 | 3 | 0
Educ 9a | Andragogy of Learning including Principles of Trainer's Methodology 1 | 3 | 0
Res 1 | Technology Research 1 | 3 | 0
## 3 2nd
FSM 9 | Cafeteria and Catering Management | 2 | 1
Educ 10 | Assessment in Learning 2 with Focus on Trainer's Methodology I & II | 3 | 0
FSM 10 | Work-based Learning with Emphasis on Trainer's Methodology | 3 | 0
Res 2 | Technology Research 2 | 3 | 0
GE Hist | Readings in Philippine History | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE USelf | Understanding the Self | 3 | 0
GE Gen Soc | Gender and Society | 3 | 0
## 3 summer
FSM 11 | Supervised Industrial Training (270 hrs) | 3 | 0 | noroom
## 4 1st
FS 1 | Observation of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
FS 2 | Participation and Teaching Assistantship | 3 | 0 | noroom
IC CE 1 | Competency Enhancement 1 | 1 | 0
IC CE 2 | Competency Enhancement 2 | 1 | 0
## 4 2nd
Educ 11 | Teaching Internship | 6 | 0 | noroom
IC CE 3 | Competency Enhancement 3 | 1 | 0
""")

# Old BEED (CMO 74 s. 2017). 1-1 prints PE 1 as 3 and NSTP 1 as 2 (swapped); recorded as 2 and 3.
add_old('BEED', """
## 1 1st
GE Eth | Ethics | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
GE USelf | Understanding the Self | 3 | 0
Educ 1 | The Child and Adolescent Learners and Learning Principles | 3 | 0
Educ 2 | The Teaching Profession | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE Art App | Art Appreciation | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
GE Rizal | Life and Works of Rizal | 3 | 0
GE ConWorld | The Contemporary World | 3 | 0
Educ 3 | Foundation of Special and Inclusive Education | 3 | 0
Educ 4 | Facilitating Learner-Centered Teaching | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE Hist | Readings in Philippine History | 3 | 0
GE LiTE | Living in the IT Era | 3 | 0
GE GenSoc | Gender and Society | 3 | 0
TSci 1 | Teaching Science in the Elementary Grades (Biology and Chemistry) | 3 | 0
TM 1 | Teaching Math in the Primary Grades | 3 | 0
TSS 1 | Teaching Social Studies in the Elementary Grades (Culture and Geography) | 3 | 0
Educ 5 | Technology for Teaching and Learning | 3 | 0
VEd 1 | Good Manners and Right Conduct | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GE PEEco | People and Earth Ecology | 3 | 0
Educ 6 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
Educ 7 | The Teacher and the School Curriculum | 3 | 0
TSci 2 | Teaching Science in the Elementary Grades (Physics, Earth and Space) | 3 | 0
TM 2 | Teaching Math in the Intermediate Grades | 3 | 0
CPMT | Content and Pedagogy for the Mother Tongue | 3 | 0
TSS 2 | Teaching Social Studies in the Elementary Grades (Philippine History and Government) | 3 | 0
TLE 1 | Edukasyong Pantahanan at Pangkabuhayan | 3 | 0
TFil 1 | Pagtuturo ng Filipino sa Elementarya (Estruktura at Gamit ng Wikang Filipino) | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
Educ 8 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
Educ 9 | Assessment in Learning | 3 | 0
TE 1 | Teaching English in the Elementary Grades (Language Arts) | 3 | 0
TTL | Technology for Teaching and Learning in the Elementary Grades | 3 | 0
TMEG | Teaching Music in the Elementary Grades | 3 | 0
Tarts | Teaching Arts in the Elementary Grades | 3 | 0
Res 1 | Research in Elementary Teaching | 3 | 0
## 3 2nd
Educ 10 | Assessment in Learning 2 | 3 | 0
Elective | Teaching in the Multi-Grade Classes | 3 | 0
TE 2 | Teaching English in the Elementary Grades Through Literature | 3 | 0
TPEH 1 | Teaching Physical Education and Health in the Elementary Grades | 3 | 0
TFil 2 | Pagtuturo ng Filipino sa Elementarya II (Panitikan ng Pilipinas) | 3 | 0
Res 2 | Research in Elementary Teaching 2 | 3 | 0
TLE 2 | Edukasyong Pantahanan at Pangkabuhayan with Entrepreneurship | 3 | 0
## 4 1st
FS 1 | Observation of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
FS 2 | Participation and Teaching Assistantship | 3 | 0 | noroom
IC CE 1 | Competency Enhancement (GenEd) | 1 | 0
IC CE 2 | Competency Enhancement (Major) | 1 | 0
## 4 2nd
Educ 11 | Teaching Internship | 6 | 0 | noroom
IC CE 3 | Competency Enhancement (Prof Ed) | 1 | 0
""")

add_old('BSED-FIL', """
## 1 1st
GE PurComm | Purposive Communication / Malayuning Komunikasyon | 3 | 0
GE Hist | Readings in Philippine History / Mga Babasahin hinggil sa Kasaysayan ng Pilipinas | 3 | 0
IC Fil | Kontekstuwalisadong Komunikasyon sa Filipino | 3 | 0
GE LiTE | Living in the IT Era | 3 | 0
GE PhilInCom | Mga Katutubong Pamayanan ng Pilipinas | 3 | 0
Educ 1 | The Child and Adolescent Learners and Learning Principles | 3 | 0
Educ 2 | The Teaching Profession | 3 | 0
FM 1 | Introduksyon sa Pag-aaral ng Wika | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE U-Self | Understanding the Self / Pag-unawa sa Sarili | 3 | 0
GE Rizal | Life and Works of Rizal / Buhay at Kadakilaan ni Rizal | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
Educ 3 | Foundations of Special and Inclusive Education | 3 | 0
Educ 4 | Facilitating Learner-Centered Teaching | 3 | 0
FM 2 | Panimulang Lingwistika | 3 | 0
FM 3 | Estruktura ng Wikang Filipino | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE Math | Mathematics in the Modern World | 3 | 0
GE GenSoc | Gender and Society | 3 | 0
Educ 5 | Technology for Teaching and Learning 1 | 3 | 0
FM 4 | Introduksyon sa Pagsasalin | 3 | 0
FM 5 | Mga Natatanging Diskurso sa Wika at Panitikan | 3 | 0
FM 6 | Introduksyon sa Pamamahayag | 3 | 0
FM 7 | Ugnayan ng Wika, Kultura at Lipunan | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GE Eth | Ethics / Etika | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
Educ 6 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
Educ 7 | The Teacher and the School Curriculum | 3 | 0
FM 8 | Technology for Secondary Language Education (Filipino) | 3 | 0
FM 9 | Kulturang Popular | 3 | 0
FM 10 | Sanaysay at Talumpati | 3 | 0
FM 11 | Maikling Kwento at Nobelang Filipino | 3 | 0
FM 12 | Panitikan ng Rehiyon | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
Educ 8 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
Educ 9 | Assessment in Learning 1 | 3 | 0
FM 13 | Ang Filipino sa Kurikulum ng Batayang Edukasyon | 3 | 0
FM 14 | Barayti at Baryasyon ng Wika | 3 | 0
FM 15 | Panulaang Filipino | 3 | 0
FM 16 | Introduksyon sa Pananaliksik-Wika at Panitikan 1 | 3 | 0
Elective 1 | Filipino Bilang Ikalawang Wika | 3 | 0
## 3 2nd
GE ConWorld | The Contemporary World | 3 | 0
Educ 10 | Assessment in Learning 2 | 3 | 0
FM 17 | Dulaang Filipino | 3 | 0
FM 18 | Panunuring Pampanitikan | 3 | 0
FM 19 | Paghahanda at Ebalwasyon ng Kagamitang Panturo | 3 | 0
FM 20 | Pagtuturo at Pagtataya ng Makrong Kasanayang Pangwika | 3 | 0
Elective 2 | Pananaliksik-Wika at Panitikan 2 | 3 | 0
## 4 1st
FS 1 | Observations of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
FS 2 | Participation and Teaching Assistantship | 3 | 0 | noroom
IC CE 1 | Competency Enhancement 1 | 1 | 0
IC CE 2 | Competency Enhancement 2 | 1 | 0
## 4 2nd
Educ 11 | Teaching Internship | 6 | 0 | noroom
IC CE 3 | Competency Enhancement 3 | 1 | 0
""")

add_old('BSED-MATH', """
## 1 1st
GE Eth | Ethics | 3 | 0
GE PurComm | Purposive Communication | 3 | 0
GE Math | Mathematics in the Modern World | 3 | 0
Educ 1 | The Child and Adolescent Learners and Learning Principles | 3 | 0
Educ 2 | The Teaching Profession | 3 | 0
MM 1 | History of Math | 3 | 0
MM 2 | College and Advanced Algebra | 3 | 0
PE 1 (PATHFit 1) | Movement Competency Training or MCT | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GE USelf | Understanding the Self | 3 | 0
GE ArtApp | Art Appreciation | 3 | 0
Educ 3 | Foundations of Special and Inclusive Education | 3 | 0
Educ 4 | Facilitating Learner-Centered Teaching | 3 | 0
MM 3 | Trigonometry | 3 | 0
MM 4 | Plane and Solid Geometry | 3 | 0
MM 5 | Logic and Set Theory | 3 | 0
PE 2 (PATHFit 2) | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GE Rizal | Life and Works of Rizal / Buhay at Kadakilaan ni Rizal | 3 | 0
GE Con World | The Contemporary World | 3 | 0
GE Hist | Readings in Philippine History / Mga Babasahin Hinggil sa Kasaysayan ng Pilipinas | 3 | 0
Educ 5 | Technology for Teaching and Learning 1 | 3 | 0
MM 6 | Calculus 1 with Analytic Geometry | 4 | 0
MM 8 | Elementary Statistics & Probability | 3 | 0
MM 7 | Mathematics of Investment | 3 | 0
PE 3 (PATHFit 3) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GE LITE | Living in the IT Era | 3 | 0
GE STS | Science, Technology and Society | 3 | 0
Educ 6 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
Educ 7 | The Teacher and the School Curriculum | 3 | 0
MM 10 | Calculus 2 | 4 | 0
MM 9 | Modern Geometry | 3 | 0
MM 11 | Advanced Statistics | 3 | 0
MM 12 | Linear Algebra | 3 | 0
PE 4 (PATHFit 4) | Choice of Dance, Sports, Martial Arts, Group Exercise, Outdoor and Adventure Activities | 2 | 0 | noroom
## 3 1st
Educ 8 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
Educ 9 | Assessment in Learning 1 | 3 | 0
MM 13 | Calculus 3 | 3 | 0
MM 14 | Number Theory | 3 | 0
MM 15 | Problem Solving, Mathematical Investigations and Modeling | 3 | 0
MM 16 | Principles and Strategies in Teaching Mathematics | 3 | 0
MM 17 | Research in Mathematics 1 | 3 | 0
## 3 2nd
GE Gen Soc | Gender and Society | 3 | 0
GE Entrep | The Entrepreneurial Mind | 3 | 0
Educ 10 | Assessment in Learning 2 | 3 | 0
MM 18 | Abstract Algebra | 3 | 0
MM 19 | Research in Mathematics 2 | 4 | 0
MM 20 | Technology for Teaching and Learning 2 - Instrumentation and Technology in Mathematics | 3 | 0
MM 21 | Assessment and Evaluation in Mathematics | 3 | 0
## 4 1st
FS 1 | Observations of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
FS 2 | Participation and Teaching Assistantship | 3 | 0 | noroom
IC CE 1 | Competency Enhancement (GenEd) | 1 | 0
IC CE 2 | Competency Enhancement (Major) | 1 | 0
## 4 2nd
Educ 11 | Teaching Internship | 6 | 0 | noroom
IC CE 3 | Competency Enhancement 3 | 1 | 0
""")

# BPED — CMO 80 s. 2017, effective A.Y. 2026-2027. The prospectus reuses EDPEM 115-118 in 2-1 and EDPEM 119 in
# 2-2 (the same codes appear again in year 3). Following the order of the old PEM 5-9 numbering, the 2nd-year
# ones are recorded as EDPEM 105-109.
add('BPED', *NEW, OLD22, """
## 1 1st
GEAH 5 | Purposive Communication | 3 | 0
GEAH 15 | Malayuning Komunikasyon sa Filipino | 3 | 0
EDUC 111 | The Child and Adolescent Learners and Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
EDPEM 101 | Philosophical and Socio-Anthropological Foundations of Physical Education and Sports | 3 | 0
EDPEM 102 | Anatomy and Physiology of Human Movement | 3 | 0
PATHFIT 1 | Movement and Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 1 | Understanding the Self | 3 | 0
GESS 2 | Readings in Philippine History | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
EDUC 113 | Foundation of Special and Inclusive Education | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
EDPEM 103 | Physiology of Exercise and Physical Activity | 3 | 0
EDPEM 104 | Principles of Motor Control and Learning of Exercise, Sports and Dance | 3 | 0
PATHFIT 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 6 | Art Appreciation | 3 | 0
GESS 8 | Ethics | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
EDUC 115 | Technology for Teaching & Learning 1 | 3 | 0
EDPEM 105 | Sports & Exercise Psychology | 3 | 0
EDPEM 106 | Movement Education | 3 | 0
EDPEM 107 | Philippine Traditional Games & Sports | 3 | 0
EDPEM 108 | Philippine Traditional Dance | 3 | 0
PATHFIT 3 | Choice of Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
EDPEM 110 | Curriculum & Assessment for Physical Education & Health Education | 3 | 0
EDPEM 111 | Swimming and Aquatics | 3 | 0
EDPEM 112 | International Dance and Other Forms | 3 | 0
EDUC 116 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
EDUC 117 | The Teacher and the School Curriculum | 3 | 0
EDPEM 109 | Individual and Dual Sports (Racket Sports, Athletics, Martial Arts) | 3 | 0
PATHFIT 4 | Choice of Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
EDUC 118 | The Teacher and the Community, School Culture & Organizational Leadership | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
EDPEM 113 | Drug Education, Consumer Health Education and Healthy Eating | 3 | 0
EDPEM 114 | Personal, Community and Environmental Health | 3 | 0
EDPEM 115 | Applied Motor Control and Learning of Exercise, Sports and Dance | 3 | 0
EDPEM 116 | Technology Application (Teaching PE & Health Education) | 3 | 0
EDPEM 117 | Research 1 in PE | 3 | 0
EDPEM 123 | Music in Secondary Curriculum | 3 | 0
## 3 2nd
GESS 12 | Gender and Society | 3 | 0
EDPEM 118 | Team Sports (Soccer/Football, Basketball, Volleyball, Baseball, Softball) | 3 | 0
EDPEM 119 | Coordinated School Health Program | 3 | 0
EDPEM 120 | Process of Teaching PE & Health Education | 3 | 0
EDPEM 121 | Emergency Preparedness & Safety Management | 3 | 0
EDPEM 122 | Research 2 in PE | 3 | 0
EDUC 120 | Assessment in Learning 2 | 3 | 0
ELECT 2 | Arts in Secondary Curriculum | 3 | 0
## 4 1st
EDUC 130 | Observations of Teaching-Learning in the Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement 1 (General Education) | 1 | 0
EDCOMP 103 | Competency Enhancement 2 (Specialization) | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 102 | Competency Enhancement 3 (Professional Education) | 1 | 0
""")

# BSED-ENG — CMO 75 s. 2017, effective A.Y. 2026-2027. PATHFit 2 printed with 2 lab units (sub-total says 0).
add('BSED-ENG', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 7 | Science, Technology, and Society | 3 | 0
EDUC 111 | The Child & Adolescent Learners & Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
EDEN 111 | Introduction to Linguistics | 3 | 0
EDEN 112 | Language, Culture and Society | 3 | 0
EDEN 113 | Structures of English | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 6 | Art Appreciation | 3 | 0
GEAH 8 | Ethics | 3 | 0
GEAH 15 | Malayuning Komunikasyon sa Filipino | 3 | 0
EDUC 113 | Foundation of Special & Inclusive Education with Integration of Indigenous People Studies | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
EDEN 114 | Principles & Theories of Language Acquisition & Learning | 3 | 0
EDEN 115 | Mythology & Folklore | 3 | 0
EDEN 116 | Teaching and Assessment of the Macroskills | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 2 | Readings in Philippine History | 3 | 0
GESS 12 | Gender and Society with Integration of Gender and Global Citizenship | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
EDEN 121 | Speech and Theater Arts | 3 | 0
EDEN 122 | Children and Adolescent Literature | 3 | 0
EDEN 123 | Language Programs and Policies in Multilingual Societies | 3 | 0
EDEN 124 | Teaching and Assessment of Grammar | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GEAH 5 | Purposive Communication | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
EDUC 116 | Building & Enhancing New Literacies Across the Curriculum | 3 | 0
EDUC 117 | The Teacher and the School Curriculum | 3 | 0
EDEN 125 | Survey of Philippine Literature in English | 3 | 0
EDEN 126 | Survey of Afro Asian Literature | 3 | 0
EDEN 127 | Survey of English and American Literature | 3 | 0
EDEN 128 | Contemporary, Popular, and Emergent Literature | 3 | 0
EDEN 129 | Technology for Teaching and Learning 2 (Technology in Secondary Language Education) | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
GESS 3 | The Contemporary World | 3 | 0
EDUC 118 | The Teacher and Community, School Culture and Organizational Leadership | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
EDEN 131 | Technical Writing | 3 | 0
EDEN 132 | Literary Criticism | 3 | 0
EDEN 133 | Language Education Research 1 | 3 | 0
EDEN 138 | Remedial Instruction | 3 | 0
## 3 2nd
EDUC 120 | Assessment in Learning 2 | 3 | 0
EDEN 134 | Language Learning Materials Development | 3 | 0
EDEN 135 | Campus Journalism | 3 | 0
EDEN 136 | Teaching and Assessment of Literature Studies | 3 | 0
EDEN 137 | Language Education Research 2 | 3 | 0
EDEN 139 | Stylistics and Discourse Analysis | 3 | 0
## 4 1st
EDUC 130 | Observations of Teaching-Learning in the Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement 1 (General Education) | 1 | 0
EDCOMP 102 | Competency Enhancement 2 (Specialization) | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 103 | Competency Enhancement 3 (Professional Education) | 1 | 0
""")

# BSED-FIL — CMO 75 s. 2017, effective A.Y. 2026-2027. Ethics is printed as GESS 8.
add('BSED-FIL', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 7 | Science, Technology, and Society | 3 | 0
EDUC 111 | The Child and Adolescent Learners and Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
EDFIL 100 | Konstekstwalisadong Komunikasyon sa Filipino | 3 | 0
EDFIL 101 | Introduksiyon sa Pag-aaral ng Wika | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 8 | Ethics | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
EDUC 113 | Foundation of Special and Inclusive Education | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
EDFIL 102 | Panimulang Linggwistika | 3 | 0
EDFIL 103 | Estruktura ng Wikang Filipino | 3 | 0
EDFIL 104 | Introduksiyon sa Pagsasalingwika | 3 | 0
PATHFit 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 2 | Readings in Philippine History | 3 | 0
GESS 12 | Gender and Society | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
EDFIL 105 | Mga Natatanging Diskurso sa Wika at Panitikan | 3 | 0
EDFIL 106 | Introduksiyon sa Pamamahayag | 3 | 0
EDFIL 107 | Ugnayan ng Wika, Kultura at Lipunan | 3 | 0
EDFIL 108 | Kulturang Popular | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESS 9 | Life and Works of Rizal | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GEAH 11 | Great Books | 3 | 0
EDUC 116 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
EDUC 117 | The Teacher and The School Curriculum | 3 | 0
EDFIL 109 | Sanaysay at Talumpati | 3 | 0
EDFIL 110 | Maikling Kwento at Nobelang Filipino | 3 | 0
EDFIL 111 | Panitikan ng Rehiyon | 3 | 0
EDFIL 112 | Ang Filipino sa Kurikulum ng Batayang Edukasyon | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
GESS 3 | The Contemporary World | 3 | 0
EDUC 118 | The Teacher and The Community, School Culture and Organizational Leadership | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
EDFIL 113 | Barayti at Baryasyon ng Wika | 3 | 0
EDFIL 114 | Panulaang Filipino | 3 | 0
EDFIL 115 | Research 1 (Pananaliksik sa Wika at Panitikan) | 3 | 0
## 3 2nd
EDUC 120 | Assessment in Learning 2 | 3 | 0
EDFIL 116 | Technology for Teaching and Learning 2 (Technology for Secondary Language Education) | 3 | 0
EDFIL 117 | Dulaang Filipino | 3 | 0
EDFIL 118 | Panunuring Pampanitikan | 3 | 0
EDFIL 119 | Paghahanda at Ebalwasyon ng Kagamitang Panturo | 3 | 0
EDFIL 120 | Pagtuturo at Pagtataya ng Makrong Kasanayang Pangwika | 3 | 0
EDFIL 140 | Research 2 (Pananaliksik - Wika at Panitikan) | 3 | 0
## 4 1st
EDUC 130 | Observations of Teaching-Learning in the Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement 1 (General Education) | 1 | 0
EDCOMP 102 | Competency Enhancement 2 (Specialization) | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 103 | Competency Enhancement 3 (Professional Education) | 1 | 0
""")

# BSED-MATH — CMO 75 s. 2017, effective A.Y. 2026-2027. MATH 121/123/124 are printed without the ED prefix.
add('BSED-MATH', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
EDUC 111 | The Child and Adolescent Learners and Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
EDMATH 111 | History of Mathematics | 3 | 0
EDMATH 112 | College and Advanced Algebra | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 6 | Art Appreciation | 3 | 0
GESS 8 | Ethics | 3 | 0
EDUC 113 | Foundations of Special and Inclusive Education | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
EDMATH 113 | Trigonometry | 3 | 0
EDMATH 114 | Plane and Solid Geometry | 3 | 0
EDMATH 115 | Logic and Set Theory | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 2 | Readings in Philippine History | 3 | 0
GESS 12 | Gender and Society | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
EDMATH 116 | Calculus 1 with Analytic Geometry | 4 | 0
EDMATH 117 | Elementary Statistics & Probability | 3 | 0
EDMATH 118 | Math of Investment | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GEAH 5 | Purposive Communication | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
EDUC 116 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
EDUC 117 | Teacher and the School Curriculum | 3 | 0
EDMATH 119 | Calculus 2 | 4 | 0
EDMATH 120 | Advanced Statistics | 3 | 0
MATH 121 | Abstract Algebra | 3 | 0
MATH 124 | Modern Geometry | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
GESS 3 | The Contemporary World | 3 | 0
EDUC 118 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
EDMATH 121 | Calculus 3 | 3 | 0
EDMATH 122 | Number Theory | 3 | 0
EDMATH 123 | Problem Solving, Mathematical Investigations and Modeling | 3 | 0
EDMATH 124 | Principles and Strategies in Teaching Mathematics | 3 | 0
EDMATH 125 | Research in Mathematics 1 | 3 | 0
## 3 2nd
GEAH 15 | Malayuning Komunikasyon | 3 | 0
EDUC 120 | Assessment in Learning 2 | 3 | 0
EDMATH 126 | Research in Mathematics 2 | 3 | 0
EDMATH 127 | Technology for Teaching and Learning 2 - Instrumentation and Technology in Mathematics | 3 | 0
EDMATH 128 | Assessment and Evaluation in Mathematics | 3 | 0
MATH 123 | Linear Algebra | 3 | 0
## 4 1st
EDUC 130 | Observations of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement 1 (General Education) | 1 | 0
EDCOMP 102 | Competency Enhancement 2 (Major) | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 103 | Competency Enhancement 3 | 1 | 0
""")

# BSED-SCI — CMO 75 s. 2017, effective A.Y. 2026-2027. Labs are separate "a" courses, as printed.
add('BSED-SCI', *NEW, OLD22, """
## 1 1st
GESS 1 | Understanding the Self | 3 | 0
GESS 2 | Readings in Philippine History | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
GESS 10 | Gender and Society | 3 | 0
EDUC 111 | The Child and Adolescent Learners & Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
ED SCI 1 | Integrated Science | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
GESS 8 | Ethics | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GEAH 15 | Malayuning Komunikasyon sa Filipino | 3 | 0
ES 100 | Environmental Science | 3 | 0
EDUC 113 | Foundation of Special and Inclusive Education | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
PATHFit 2 | Exercise-Based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 3 | The Contemporary World | 3 | 0
GESS 13 | Living in the IT Era | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
EARTHS 3 | Earth Science | 3 | 0
BIO 11 | Anatomy and Physiology (Lecture) | 3 | 0
BIO 11a | Anatomy and Physiology (Laboratory) | 0 | 1
CHEM 21 | Inorganic Chemistry (Lecture) | 3 | 0
CHEM 21a | Inorganic Chemistry (Laboratory) | 0 | 2
PHYS 10 | Fluid Mechanics | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
EDUC 116 | Building & Enhancing New Literacies across the Curriculum | 3 | 0
EDUC 117 | The Teacher and the School Curriculum | 3 | 0
METEO 1 | Meteorology | 3 | 0
ASTRO 1 | Astronomy | 3 | 0
BIO 12 | Genetics (Lecture) | 3 | 0
BIO 12a | Genetics (Laboratory) | 0 | 1
CHEM 22 | Organic Chemistry (Lecture) | 3 | 0
CHEM 22a | Organic Chemistry (Laboratory) | 0 | 2
PHYS 11 | Thermodynamics (Lecture) | 3 | 0
PHYS 11a | Thermodynamics (Laboratory) | 0 | 1
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
EDUC 118 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
ED SCI 2 | Research in Teaching Science 1 | 3 | 0
BIO 13 | Microbiology and Parasitology (Lecture) | 3 | 0
BIO 13a | Microbiology and Parasitology (Laboratory) | 0 | 1
CHEM 23 | Analytical Chemistry (Lecture) | 3 | 0
CHEM 23a | Analytical Chemistry (Laboratory) | 0 | 2
CHEM 24 | Biochemistry | 3 | 0
PHYS 12 | Electricity and Magnetism (Lecture) | 3 | 0
PHYS 12a | Electricity and Magnetism (Laboratory) | 0 | 1
## 3 2nd
EDUC 120 | Assessment in Learning 2 | 3 | 0
ED SCI 3 | The Teaching of Science (Teaching in the Specialized Field) | 3 | 0
ED SCI 4 | Technology for Teaching and Learning 2 (Science) | 3 | 0
ED SCI 5 | Research in Teaching Science 2 | 3 | 0
BIO 14 | Cell and Molecular Biology (Lecture) | 3 | 0
BIO 14a | Cell and Molecular Biology (Laboratory) | 0 | 1
PHYS 13 | Waves and Optics (Lecture) | 3 | 0
PHYS 13a | Waves and Optics (Laboratory) | 0 | 1
PHYS 14 | Modern Physics | 3 | 0
## 4 1st
EDUC 130 | Observations of Teaching-Learning in the Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement 1 (General Education) | 1 | 0
EDCOMP 102 | Competency Enhancement 2 (Specialization) | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 103 | Competency Enhancement 3 (Professional Education) | 1 | 0
""")

# BTVTED major in Food Service Management — CMO 79 s. 2017, effective A.Y. 2026-2027.
# FSM 120 Supervised Industrial Training (320 hours) is off-campus: noroom.
add('BTVTED', *NEW, OLD22, """
## 1 1st
GESS 8 | Ethics | 3 | 0
GEAH 15 | Malayuning Komunikasyon sa Filipino | 3 | 0
GEAH 11 | Great Books | 3 | 0
EDUC 111 | The Child and Adolescent Learners and Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
FSM 111 | Food Selection and Preparation | 2 | 3
FSM 112 | Meal Management | 2 | 1
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESS 1 | Understanding the Self | 3 | 0
GESS 2 | Readings in Philippine History | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
EDUC 113 | Foundation of Special and Inclusive Education | 3 | 0
EDUC 114a | Facilitating Learner-Centered Teaching: The Learner-Centered Approaches with Emphasis on Trainer's Methodology 1 | 3 | 0
FSM 113 | Food and Beverages Services | 2 | 3
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GEAH 5 | Purposive Communication | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
FSM 114 | Advanced Baking | 2 | 3
FSM 115 | Bartending and Bar Management | 2 | 3
TLE 101 | Introduction to Industrial Arts | 3 | 0
TLE 104 | Introduction to AFA | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercises/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
GESS 3 | The Contemporary World | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 10 | Gender and Society | 3 | 0
EDUC 116a | Building and Enhancing New Literacies Across the Curriculum with Emphasis on the 21st Century Skills | 3 | 0
EDUC 117a | Curriculum Development and Evaluation with Emphasis on Trainer's Methodology II | 3 | 0
FSM 116 | General Cookery | 2 | 3
TLE 105 | Entrepreneurship | 3 | 0
TLE 102 | Home Economics Literacy | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercises/Outdoor Activities | 2 | 0 | noroom
## 3 1st
EDUC 118a | The Teacher and the Community, School Culture and Organizational Leadership with Focus on the Philippine TVET System | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
EDUC 121 | Andragogy of Learning including Principles of Trainer's Methodology 1 | 3 | 0
TECHRES 101 | Technology Research 1 | 3 | 0
FSM 117 | Food Processing, Packaging and Labelling | 2 | 3
FSM 118 | International Cuisine, Culinary Arts and Techniques | 2 | 3
TLE 103 | Teaching ICT as an Exploratory Course | 3 | 0
TLE 106 | Teaching Common Competencies in IA | 3 | 0
## 3 2nd
EDUC 120a | Assessment in Learning 2 with Focus on Trainer's Methodology 1 & 2 | 3 | 0
TECHRES 102 | Technology Research 2 | 3 | 0
EDUC 122 | Work-based Learning with Emphasis on Trainer's Methodology | 3 | 0
FSM 119 | Cafeteria and Catering Management | 2 | 3
TLE 107 | Teaching Common Competencies in HE | 3 | 0
TLE 108 | Teaching Common Competencies in ICT | 3 | 0
TLE 109 | Teaching Common Competencies in AFA | 3 | 0
TLE 120 | Technology for Teaching and Learning 2 (TLE) | 3 | 0
## 3 summer
FSM 120 | Supervised Industrial Training (320 hours) | 0 | 4 | noroom
## 4 1st
EDUC 130 | Observation of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement - General Education | 1 | 0
EDCOMP 102 | Competency Enhancement - Specialization | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 103 | Competency Enhancement - Professional Courses | 1 | 0
""")

# BECEd — new program, CMO 76 s. 2017, effective A.Y. 2026-2027. No older curriculum.
# Purposive Communication is printed as GESS 5 (it is GEAH 5 elsewhere). EDUC 118/119 titles are swapped
# against the other BSED prospectuses; recorded as printed.
add('BECED', *NEW, None, """
## 1 1st
GESS 2 | Readings in Philippine History | 3 | 0
GEAH 5 | Purposive Communication | 3 | 0
GEAH 11 | Great Books | 3 | 0
EDUC 111 | The Child and Adolescent Learners and Learning Principles | 3 | 0
EDUC 112 | The Teaching Profession | 3 | 0
ECED 101 | Foundation of Early Childhood Education | 3 | 0
ECED 102 | Infant and Toddler Program | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESTM 4 | Mathematics in the Modern World | 3 | 0
EDUC 113 | Foundation of Special and Inclusive Education | 3 | 0
EDUC 114 | Facilitating Learner-Centered Teaching | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
ECED 103 | Child Development | 3 | 0
ECED 104 | Health, Nutrition and Safety | 3 | 0
ECED 105 | Play and Developmentally Appropriate Practices in Early Childhood Education | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
GESS 8 | Ethics | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GESS 13 | The Entrepreneurial Mind | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
ECED 106 | Technology for Teaching and Learning 2 - Utilization of Instructional Technology of Early Childhood Education | 3 | 0
ECED 107 | Creative Arts, Music and Movement in Early Childhood Education | 3 | 0
ECED 108 | Children's Literature | 3 | 0
ECED 109 | Inclusive Education in Early Childhood Settings | 3 | 0
PATHFit 3 | Exercise Outdoor and Adventure Activities | 2 | 0 | noroom
## 2 2nd
GESS 1 | Understanding the Self | 3 | 0
EDUC 116 | Building and Enhancing New Literacies Across the Curriculum | 3 | 0
EDUC 117 | The Teacher and the School Curriculum | 3 | 0
EDUC 118 | Assessment in Learning 1 | 3 | 0
ECED 110 | Early Learning Environment | 3 | 0
ECED 111 | Guiding Children's Behavior and Moral Development | 3 | 0
ECED 112 | Content and Pedagogy in the Mother Tongue-Based Multilingual Education | 3 | 0
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
GESS 12 | Gender and Society | 3 | 0
EDUC 119 | The Teacher and the Community, School Culture and Organizational Leadership | 3 | 0
ECED 113 | Assessment of Children's Development and Learning | 3 | 0
ECED 114 | Literacy Development | 3 | 0
ECED 115 | Numeracy Development | 3 | 0
ECED 116 | Early Childhood Education Curriculum Models | 3 | 0
ECED 117 | Social Studies in Early Childhood Education with Indigenous Peoples Education | 3 | 0
ECED 118 | Research in Early Childhood Education 1 | 3 | 0
## 3 2nd
GESS 3 | The Contemporary World | 3 | 0
GESTM 7 | Science, Technology and Society | 3 | 0
EDUC 120 | Assessment in Learning 2 | 3 | 0
ECED 119 | Science in Early Childhood Education | 3 | 0
ECED 120 | Management of Early Childhood Education Programs | 3 | 0
ECED 121 | Family, School and Community Partnership | 3 | 0
ECED 122 | Research in Early Childhood Education 2 | 3 | 0
ECED 123 | Teaching in Multi-age Classes | 3 | 0
## 4 1st
EDUC 130 | Observations of Teaching-Learning in the Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement 1 (General Education) | 1 | 0
EDCOMP 102 | Competency Enhancement 2 (Specialization) | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 103 | Competency Enhancement 3 (Professional Education) | 1 | 0
""")

# BTLEd major in Agri-Fishery Arts — new program, CMO 78 s. 2017, effective A.Y. 2026-2027. No older curriculum.
add('BTLED-AFA', *NEW, None, """
## 1 1st
GEAH 5 | Purposive Communication | 3 | 0
GESTM 11 | Environmental Science | 3 | 0
GESTM 7 | Science, Technology, and Society | 3 | 0
GESS 1 | Understanding the Self | 3 | 0
GESS 3 | The Contemporary World | 3 | 0
GESTM 4 | Mathematics in the Modern World | 3 | 0
EDTLE 104a | Agri-Fishery Arts Part 1 | 3 | 0
PATHFit 1 | Movement Competency Training | 2 | 0 | noroom
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
## 1 2nd
GESTM 13 | Living in the IT Era | 3 | 0
GESS 8 | Ethics | 3 | 0
EDUC 111 | The Child & Adolescent Learner & Learning Principles | 3 | 0
GESS 9 | Life and Works of Rizal | 3 | 0
GEAH 6 | Art Appreciation | 3 | 0
EDTLE 104b | Agri-Fishery Arts Part 2 | 2 | 1
GESS 2 | Readings in Philippine History | 3 | 0
PATHFit 2 | Exercise-based Fitness Activities | 2 | 0 | noroom
NSTP 2 | National Service Training Program 2 | 3 | 0 | noroom
## 2 1st
EDAFA 101 | Crop Production Technology 1: Field Crops/Cereals | 2 | 1
EDTLE 101a | Introduction to IA Part 1 | 2 | 1
EDTLE 102 | Home Economics Literacy | 3 | 0
EDAFA 102 | Principles of Crop Protection | 2 | 1
EDUC 112 | The Teaching Profession | 3 | 0
EDUC 113 | Foundation of Special and Inclusive Education | 3 | 0
EDUC 114a | Facilitating Learner-Centered Teaching: The Learner-Centered Approaches with Emphasis on Trainer's Methodology 1 | 3 | 0
EDUC 115 | Technology for Teaching and Learning 1 | 3 | 0
PATHFit 3 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 2 2nd
EDUC 116a | Building and Enhancing Literacy Across the Curriculum with Emphasis on the 21st Century Skills | 3 | 0
EDUC 118a | The Teacher & the Community, School Culture & Organizational Leadership with Focus on Phil. TVET System | 3 | 0
EDTLE 110 | Family and Consumer Life Skills | 2 | 1
EDAFA 103 | Crop Production Technology 2: Horticultural and Crop Production | 2 | 1
EDTLE 101b | Introduction to Industrial Arts 2 | 2 | 1
EDAFA 104 | Animal Production Technology 1: Poultry Production | 2 | 1
EDAFA 105 | Aquatic Resource and Ecology | 2 | 1
PATHFit 4 | Dance/Sports/Martial Arts/Group Exercise/Outdoor Activities | 2 | 0 | noroom
## 3 1st
EDUC 117b | Curriculum Development & Evaluation with Emphasis on Trainer's Methodology 2 | 3 | 0
EDUC 119 | Assessment in Learning 1 | 3 | 0
EDAFA 106 | Organic Agriculture | 2 | 1
EDAFA 107 | Animal Production Technology 2: Swine Production & Management | 2 | 1
EDAFA 108 | Aquaculture | 2 | 1
EDTLE 120 | Technology for Teaching and Learning 2 | 3 | 0
EDTLE 103a | Introduction to ICT Specializations 1 | 2 | 1
GESS 12 | Gender and Society | 3 | 0
## 3 2nd
EDUC 120a | Assessment in Learning 2 with Focus on Trainer's Methodology 1 & 2 | 3 | 0
EDAFA 109 | Crop Production Technology 3: Farming System | 2 | 1
EDAFA 110 | Fish Capture, Fishing Gear Repair and Maintenance | 2 | 1
EDAFA 111 | Animal Production Technology 3: Ruminant Production | 2 | 1
EDAFA 112 | Fish Product Packaging | 2 | 1
EDTLE 103b | Introduction to ICT Specializations 2 | 2 | 1
EDTLE 105 | Entrepreneurship | 2 | 1
TECHRES 101 | Technology Research 1 | 3 | 0
## 4 1st
TECHRES 102 | Technology Research 2 | 3 | 0
EDUC 130 | Observation of Teaching-Learning in Actual School Environment | 3 | 0 | noroom
EDUC 140 | Participation and Teaching Assistantship | 3 | 0 | noroom
EDCOMP 101 | Competency Enhancement - General Education | 1 | 0
EDCOMP 102 | Competency Enhancement - Specialization | 1 | 0
## 4 2nd
EDUC 150 | Teaching Internship | 6 | 0 | noroom
EDCOMP 103 | Competency Enhancement - Professional Courses | 1 | 0
""")
