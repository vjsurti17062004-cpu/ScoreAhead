"""
config/courses.py

Exhaustive Catalog of All Recognized Indian Degrees and Academic Qualifications:
100% Dual-Medium Support for Gujarat Technological University (GTU), Gujarat University (GU),
and Gujarat Secondary and Higher Secondary Education Board (GSHSEB).

Covers:
1. School Education: Middle School (6-8), Secondary (9-10), Higher Secondary (11-12 Science, Commerce, Arts)
   - Full GSHSEB Gujarati Medium (ગુજરાતી માધ્યમ) & English Medium (અંગ્રેજી માધ્યમ) + CBSE
2. Polytechnic & Diploma (AICTE / GTU):
   - Mechanical, Civil, Computer Engineering / IT, Electrical, Automobile, Chemical, D.Pharm
   - Dual-Medium: English Medium + Gujarati Medium (AICTE/GTU Mother Tongue Initiative)
3. College Undergraduate (UG):
   - GTU Engineering (B.Tech / B.E.): AIML, CSE, IT, Data Science, Cyber Security, Mechanical, Civil, EE, ECE, Robotics, Chemical, Biotech, Aerospace
     * Dual-Medium: English Medium + Gujarati Medium
   - Gujarat University (GU CBCS):
     * BCA (Sem 3 & 4 CBCS, Credits & Practicals) — English & Gujarati Medium
     * BBA (General & Management) — English & Gujarati Medium
     * B.Com (Accounts, Law, Banking) — English & Gujarati Medium
     * B.Sc (IT & CS) — English & Gujarati Medium
     * B.A. (Arts & Humanities) — English & Gujarati Medium
     * B.Sc Pure Sciences (PCM), B.Pharm, BPT (Physiotherapy), B.Sc Nursing, BMLT, Agriculture
     * Law: BA LLB, LLB (3-Yr), B.Arch, B.Des, BJMC, BHM
4. College Postgraduate (PG):
   - GTU MCA (Branch 94 Curriculum, Credits & Labs matching official transcript) — English & Gujarati Medium
   - Gujarat University MCA (CBCS Scheme) — English & Gujarati Medium
   - GTU M.Tech (AIML, CSE, Mech, Civil, VLSI) — English & Gujarati Medium
   - MBA (Finance, Marketing, HR, Business Analytics) — English & Gujarati Medium (GTU & GU)
   - M.Com (Advanced Accounting & Corporate Finance) — English & Gujarati Medium (GU)
   - M.Sc (IT & CS, Data Science & AI), M.Pharm, LLM
"""

import re

EDUCATION_LEVELS = [
    {
        "id": "school",
        "name": "School Education (Junior to 12th Std)",
        "badge": "GSHSEB, CBSE, ICSE & State Boards",
        "scoring_system": "percentage",
        "score_label": "Percentage (%)",
        "score_unit": "%",
        "max_score": 100.0,
        "courses": [
            {
                "id": "class_junior",
                "name": "Class 6th - 8th Standard (Middle School)",
                "terms": ["Term 1 / Half-Yearly", "Term 2 / Pre-Annual"],
                "target_term": "Final Annual Examination",
                "streams": [
                    {
                        "id": "junior_en",
                        "name": "Foundational Middle School (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Mathematics (Arithmetic & Geometry)", "General Science Part 1", "Social Studies (History & Civics)", "English Grammar & Reader"],
                        "term2_subjects": ["Mathematics (Algebra & Mensuration)", "General Science Part 2", "Social Studies (Geography)", "Hindi / Regional Language", "Computer Basics"]
                    },
                    {
                        "id": "junior_gu",
                        "name": "પ્રાથમિક શાળા ૬ થી ૮ (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["ગણિત (અંકગણિત અને ભૂમિતિ)", "સામાન્ય વિજ્ઞાન ભાગ-૧", "સામાજિક વિજ્ઞાન (ઇતિહાસ અને નાગરિક)", "ગુજરાતી ભાષા અને વ્યાકરણ"],
                        "term2_subjects": ["ગણિત (બીજગણિત)", "સામાન્ય વિજ્ઞાન ભાગ-૨", "સામાજિક વિજ્ઞાન (ભૂગોળ)", "હિન્દી / અંગ્રેજી દ્વિતીય ભાષા", "કોમ્પ્યુટર પરિચય"]
                    }
                ]
            },
            {
                "id": "class_9",
                "name": "Class 9th Standard",
                "terms": ["Term 1 / Midterm", "Term 2 / Pre-Final"],
                "target_term": "Final Annual Examination",
                "streams": [
                    {
                        "id": "class9_en",
                        "name": "General Secondary Curriculum (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Mathematics (Algebra & Number Systems)", "Science (Physics & Chemistry Fundamentals)", "Social Science (History & Pol Science)", "English Communicative"],
                        "term2_subjects": ["Mathematics (Geometry & Statistics)", "Science (Biology & Environmental Studies)", "Social Science (Geography & Economics)", "Second Language", "Information Technology"]
                    },
                    {
                        "id": "class9_gu",
                        "name": "ધોરણ ૯ માધ્યમિક અભ્યાસક્રમ (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["ગણિત (સંખ્યા પદ્ધતિ અને બીજગણિત)", "વિજ્ઞાન (ભૌતિક અને રસાયણ વિજ્ઞાન)", "સામાજિક વિજ્ઞાન (ઇતિહાસ અને રાજ્યશાસ્ત્ર)", "ગુજરાતી (પ્રથમ ભાષા)"],
                        "term2_subjects": ["ગણિત (ભૂમિતિ અને આંકડાશાસ્ત્ર)", "વિજ્ઞાન (જીવવિજ્ઞાન અને પર્યાવરણ)", "સામાજિક વિજ્ઞાન (ભૂગોળ અને અર્થશાસ્ત્ર)", "દ્વિતીય ભાષા હિન્દી/અંગ્રેજી", "ઇન્ફોર્મેશન ટેકનોલોજી"]
                    }
                ]
            },
            {
                "id": "class_10",
                "name": "Class 10th Standard (Board Exam Prep - SSC / CBSE)",
                "terms": ["Midterm & Unit Tests", "Pre-Board Examination"],
                "target_term": "Final 10th Board Examination",
                "streams": [
                    {
                        "id": "gseb_ssc_gu",
                        "name": "GSHSEB 10th SSC (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["01 ગુજરાતી (પ્રથમ ભાષા - FL)", "10 સામાજિક વિજ્ઞાન", "11 વિજ્ઞાન અને ટેકનોલોજી"],
                        "term2_subjects": ["12 ગણિત (બેઝિક/સ્ટાન્ડર્ડ)", "14 હિન્દી (દ્વિતીય ભાષા - SL)", "16 અંગ્રેજી (દ્વિતીય ભાષા - SL)"]
                    },
                    {
                        "id": "gseb_ssc_en",
                        "name": "GSHSEB 10th SSC (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["004 English (First Language - FL)", "10 Social Science", "11 Science & Technology"],
                        "term2_subjects": ["12 Mathematics (Basic/Standard)", "013 Gujarati (Second Language - SL)", "014 Hindi (Second Language - SL)"]
                    },
                    {
                        "id": "gseb_ssc_hi",
                        "name": "GSHSEB 10th SSC (हिन्दी माध्यम - Hindi Medium)",
                        "term1_subjects": ["014 हिन्दी (प्रथम भाषा - FL)", "10 सामाजिक विज्ञान", "11 विज्ञान एवं प्रौद्योगिकी"],
                        "term2_subjects": ["12 गणित (बेसिक/स्टैंडर्ड)", "013 गुजराती (द्वितीय भाषा - SL)", "16 अंग्रेजी (द्वितीय भाषा - SL)"]
                    },
                    {
                        "id": "cbse_10_en",
                        "name": "CBSE / National Secondary Board (English Medium)",
                        "term1_subjects": ["Mathematics (Standard/Basic Part 1)", "Science (Chemical Reactions & Life Processes)", "Social Science (India & Contemporary World)", "English Language & Literature"],
                        "term2_subjects": ["Mathematics (Standard/Basic Part 2)", "Science (Electricity, Magnetism & Genetics)", "Social Science (Democratic Politics & Economics)", "Second Language", "Computer Applications"]
                    }
                ]
            },
            {
                "id": "class_11",
                "name": "Class 11th Standard (Higher Secondary / HSC 1st Yr)",
                "terms": ["Midterm / Term 1", "Pre-Annual Examination"],
                "target_term": "Class 11 Final Examination",
                "streams": [
                    {
                        "id": "gseb_commerce_gu_11",
                        "name": "GSHSEB 11th General / Commerce (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["001 ગુજરાતી (FL)", "013 અંગ્રેજી (SL)", "022 અર્થશાસ્ત્ર (Economics)", "046 વાણિજ્ય વ્યવસ્થા અને સંચાલન (B.A.)"],
                        "term2_subjects": ["135 આંકડાશાસ્ત્ર (Statistics)", "154 નામાનાં મૂળતત્ત્વો (Accounts)", "337 સેક્રેટરીયલ પ્રેક્ટિસ (SPCC)"]
                    },
                    {
                        "id": "gseb_commerce_en_11",
                        "name": "GSHSEB 11th General / Commerce (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["004 English (FL)", "001 Gujarati (SL)", "022 Economics", "046 Organization of Commerce (B.A.)"],
                        "term2_subjects": ["135 Statistics", "154 Elements of Accounts", "337 Secretarial Practice (SPCC)"]
                    },
                    {
                        "id": "gseb_science_gu_11",
                        "name": "GSHSEB 11th Science (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["054 ભૌતિક વિજ્ઞાન (Physics)", "052 રસાયણ વિજ્ઞાન (Chemistry)", "050 ગણિત / 056 જીવવિજ્ઞાન", "013 અંગ્રેજી (SL)"],
                        "term2_subjects": ["ભૌતિક વિજ્ઞાન પ્રયોગ", "રસાયણ વિજ્ઞાન પ્રયોગ", "331 કોમ્પ્યુટર પરિચય", "પર્યાવરણ શિક્ષણ"]
                    },
                    {
                        "id": "gseb_science_en_11",
                        "name": "GSHSEB 11th Science (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["054 Physics", "052 Chemistry", "050 Mathematics / 056 Biology", "004 English (FL)"],
                        "term2_subjects": ["Physics Practical", "Chemistry Practical", "331 Computer Studies", "Environmental Education"]
                    },
                    {
                        "id": "gseb_arts_gu_11",
                        "name": "GSHSEB 11th Arts (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["001 ગુજરાતી (FL)", "140 મનોવિજ્ઞાન (Psychology)", "139 સમાજશાસ્ત્ર (Sociology)", "013 અંગ્રેજી (SL)"],
                        "term2_subjects": ["029 ઇતિહાસ (History)", "074 ભૂગોળ (Geography)", "136 તત્વજ્ઞાન (Philosophy)"]
                    },
                    {
                        "id": "gseb_arts_en_11",
                        "name": "GSHSEB 11th Arts (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["004 English (FL)", "140 Psychology", "139 Sociology", "001 Gujarati (SL)"],
                        "term2_subjects": ["029 History", "074 Geography", "136 Philosophy"]
                    },
                    {
                        "id": "science_pcm",
                        "name": "Science (PCM - Engineering / Technical Track - CBSE)",
                        "term1_subjects": ["Physics (Mechanics & Thermodynamics)", "Chemistry (Physical & Inorganic)", "Mathematics (Sets, Relations & Trigonometry)", "English Core"],
                        "term2_subjects": ["Physics (Oscillations, Waves & Properties of Matter)", "Chemistry (Organic Chemistry & Hydrocarbons)", "Mathematics (Calculus & Conic Sections)", "Computer Science / Physical Education"]
                    },
                    {
                        "id": "science_pcb",
                        "name": "Science (PCB - Medical / NEET Track - CBSE)",
                        "term1_subjects": ["Physics (Mechanics & Laws of Motion)", "Chemistry (Atomic Structure & Chemical Bonding)", "Biology (Diversity & Structural Organization)", "English Core"],
                        "term2_subjects": ["Physics (Thermodynamics & Waves)", "Chemistry (Organic Principles & Hydrocarbons)", "Biology (Cell Biology & Human Physiology)", "Psychology / Biotechnology"]
                    }
                ]
            },
            {
                "id": "class_12",
                "name": "Class 12th Standard (Board Examination - HSC / CBSE / ICSE)",
                "terms": ["Term 1 / Midterm", "Pre-Board Examinations"],
                "target_term": "Final 12th Board Examination",
                "streams": [
                    {
                        "id": "gseb_commerce_gu",
                        "name": "GSHSEB 12th General / Commerce (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["001 ગુજરાતી (FL)", "013 અંગ્રેજી (SL)", "022 અર્થશાસ્ત્ર (Economics)", "046 વાણિજ્ય વ્યવસ્થા અને સંચાલન (B.A.)"],
                        "term2_subjects": ["135 આંકડાશાસ્ત્ર (Statistics)", "154 નામાનાં મૂળતત્ત્વો (Accounts)", "337 સેક્રેટરીયલ પ્રેક્ટિસ (SPCC)"]
                    },
                    {
                        "id": "gseb_commerce_en",
                        "name": "GSHSEB 12th General / Commerce (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["004 English (FL)", "001 Gujarati (SL)", "022 Economics", "046 Organization of Commerce (B.A.)"],
                        "term2_subjects": ["135 Statistics", "154 Elements of Accounts", "337 Secretarial Practice (SPCC)"]
                    },
                    {
                        "id": "gseb_commerce_hi",
                        "name": "GSHSEB 12th General / Commerce (हिन्दी माध्यम - Hindi Medium)",
                        "term1_subjects": ["014 हिन्दी (FL)", "016 अंग्रेजी (SL)", "022 अर्थशास्त्र (Economics)", "046 वाणिज्य व्यवस्था एवं संचालन (B.A.)"],
                        "term2_subjects": ["135 सांख्यिकी (Statistics)", "154 नामा के मूलतत्व (Accounts)", "337 सेक्रेटेरियल प्रैक्टिस (SPCC)"]
                    },
                    {
                        "id": "gseb_science_gu",
                        "name": "GSHSEB 12th Science (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["054 ભૌતિક વિજ્ઞાન (Physics)", "052 રસાયણ વિજ્ઞાન (Chemistry)", "050 ગણિત / 056 જીવવિજ્ઞાન", "013 અંગ્રેજી (SL)"],
                        "term2_subjects": ["ભૌતિક વિજ્ઞાન પ્રાયોગિક", "રસાયણ વિજ્ઞાન પ્રાયોગિક", "331 કોમ્પ્યુટર અધ્યયન"]
                    },
                    {
                        "id": "gseb_science_en",
                        "name": "GSHSEB 12th Science (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["054 Physics", "052 Chemistry", "050 Mathematics / 056 Biology", "004 English (FL)"],
                        "term2_subjects": ["Physics Practical", "Chemistry Practical", "331 Computer Studies"]
                    },
                    {
                        "id": "gseb_science_hi",
                        "name": "GSHSEB 12th Science (हिन्दी माध्यम - Hindi Medium)",
                        "term1_subjects": ["054 भौतिक विज्ञान (Physics)", "052 रसायन विज्ञान (Chemistry)", "050 गणित / 056 जीवविज्ञान", "016 अंग्रेजी (SL)"],
                        "term2_subjects": ["भौतिक विज्ञान प्रायोगिक", "रसायन विज्ञान प्रायोगिक", "331 कंप्यूटर अध्ययन"]
                    },
                    {
                        "id": "gseb_arts_gu",
                        "name": "GSHSEB 12th Arts (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["001 ગુજરાતી (FL)", "140 મનોવિજ્ઞાન (Psychology)", "139 સમાજશાસ્ત્ર (Sociology)", "013 અંગ્રેજી (SL)"],
                        "term2_subjects": ["029 ઇતિહાસ (History)", "074 ભૂગોળ (Geography)", "136 તત્વજ્ઞાન (Philosophy)"]
                    },
                    {
                        "id": "gseb_arts_en",
                        "name": "GSHSEB 12th Arts (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["004 English (FL)", "140 Psychology", "139 Sociology", "001 Gujarati (SL)"],
                        "term2_subjects": ["029 History", "074 Geography", "136 Philosophy"]
                    },
                    {
                        "id": "gseb_arts_hi",
                        "name": "GSHSEB 12th Arts (हिन्दी माध्यम - Hindi Medium)",
                        "term1_subjects": ["014 हिन्दी (FL)", "140 मनोविज्ञान (Psychology)", "139 समाजशास्त्र (Sociology)", "016 अंग्रेजी (SL)"],
                        "term2_subjects": ["029 इतिहास (History)", "074 भूगोल (Geography)", "136 दर्शनशास्त्र (Philosophy)"]
                    },
                    {
                        "id": "science_pcm",
                        "name": "Science (PCM - JEE / Technical Track - CBSE)",
                        "term1_subjects": ["Physics (Electrostatics, Magnetism & Current)", "Chemistry (Solutions, Electrochemistry & Kinetics)", "Mathematics (Calculus, Continuity & Integrals)", "English Core"],
                        "term2_subjects": ["Physics (Optics, Modern Physics & Semiconductor Devices)", "Chemistry (d-Block Elements & Organic Compounds)", "Mathematics (Vectors, 3D Geometry & Probability)", "Computer Science / Informatics"]
                    },
                    {
                        "id": "science_pcb",
                        "name": "Science (PCB - NEET / Medical Track - CBSE)",
                        "term1_subjects": ["Physics (Electricity, Magnetism & Optics)", "Chemistry (Physical & Inorganic Chemistry)", "Biology (Reproduction & Genetics/Evolution)", "English Core"],
                        "term2_subjects": ["Physics (Modern Physics & Electronic Devices)", "Chemistry (Organic Chemistry & Biomolecules)", "Biology (Biotechnology, Ecology & Environment)", "Physical Education / Psychology"]
                    }
                ]
            }
        ]
    },
    {
        "id": "diploma",
        "name": "Polytechnic & Diploma Education",
        "badge": "AICTE & GTU Polytechnic Boards",
        "scoring_system": "spi",
        "score_label": "SPI / Percentage",
        "score_unit": "SPI",
        "max_score": 10.0,
        "courses": [
            {
                "id": "diploma_comp",
                "name": "Diploma in Computer Engineering / IT (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "diploma_comp_en",
                        "name": "Computer Engineering Polytechnic (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Programming in C", "Computer Networks", "Database Management Systems", "Digital Electronics"],
                        "term2_subjects": ["Data Structures using C++", "Operating Systems", "Web Technology & HTML/JS", "Java Programming"]
                    },
                    {
                        "id": "diploma_comp_gu",
                        "name": "કોમ્પ્યુટર એન્જિનિયરિંગ / આઈટી ડિપ્લોમા (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["સી પ્રોગ્રામિંગ (Programming in C)", "કોમ્પ્યુટર નેટવર્ક્સ (Networks)", "ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ્સ (DBMS)", "ડિજિટલ ઇલેક્ટ્રોનિક્સ"],
                        "term2_subjects": ["સી++ દ્વારા ડેટા સ્ટ્રક્ચર (Data Structures)", "ઓપરેટિંગ સિસ્ટમ્સ (Operating Systems)", "વેબ ટેકનોલોજી અને એચટીએમએલ/જેએસ", "જાવા પ્રોગ્રામિંગ (Java)"]
                    }
                ]
            },
            {
                "id": "diploma_mech",
                "name": "Diploma in Mechanical Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "diploma_mech_en",
                        "name": "Mechanical Polytechnic (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Applied Mechanics", "Thermal Engineering - I", "Engineering Drawing & CAD", "Manufacturing Workshop"],
                        "term2_subjects": ["Manufacturing Engineering", "Fluid Mechanics & Hydraulics", "Metrology & Quality Control", "Strength of Materials"]
                    },
                    {
                        "id": "diploma_mech_gu",
                        "name": "મિકેનિકલ એન્જિનિયરિંગ ડિપ્લોમા (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["એપ્લાઇડ મિકેનિક્સ (Applied Mechanics)", "થર્મલ એન્જિનિયરિંગ-૧", "એન્જિનિયરિંગ ડ્રોઇંગ અને સીએડી (CAD)", "મેન્યુફેક્ચરિંગ વર્કશોપ"],
                        "term2_subjects": ["મેન્યુફેક્ચરિંગ એન્જિનિયરિંગ", "ફ્લુઇડ મિકેનિક્સ અને હાઇડ્રોલિક્સ", "મેટ્રોલોજી અને ગુણવત્તા નિયંત્રણ", "સામગ્રીની મજબૂતાઈ (SOM)"]
                    }
                ]
            },
            {
                "id": "diploma_civil",
                "name": "Diploma in Civil Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "diploma_civil_en",
                        "name": "Civil Polytechnic (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Surveying - I", "Building Construction", "Construction Materials", "Engineering Mechanics"],
                        "term2_subjects": ["Concrete Technology", "Structural Mechanics", "Transportation Engineering", "Hydraulics & Irrigation"]
                    },
                    {
                        "id": "diploma_civil_gu",
                        "name": "સિવિલ એન્જિનિયરિંગ ડિપ્લોમા (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["સર્વેઇંગ-૧ (Surveying-I)", "બિલ્ડિંગ કન્સ્ટ્રક્શન (મકાન બાંધકામ)", "કન્સ્ટ્રક્શન મટીરીયલ્સ", "એન્જિનિયરિંગ મિકેનિક્સ"],
                        "term2_subjects": ["કોંક્રિટ ટેકનોલોજી", "સ્ટ્રક્ચરલ મિકેનિક્સ", "ટ્રાન્સપોર્ટેશન એન્જિનિયરિંગ (માર્ગ ઇજનેરી)", "હાઇડ્રોલિક્સ અને સિંચાઈ"]
                    }
                ]
            },
            {
                "id": "diploma_elect",
                "name": "Diploma in Electrical Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "diploma_elect_en",
                        "name": "Electrical Polytechnic (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Basic Electrical Engineering", "Electrical Circuits & Networks", "Electrical Measurements", "Analog Electronics"],
                        "term2_subjects": ["Electrical Machines (AC/DC)", "Power Systems Transmission", "Switchgear & Protection", "Power Electronics"]
                    },
                    {
                        "id": "diploma_elect_gu",
                        "name": "ઇલેક્ટ્રિકલ એન્જિનિયરિંગ ડિપ્લોમા (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["બેઝિક ઇલેક્ટ્રિકલ એન્જિનિયરિંગ", "ઇલેક્ટ્રિકલ સર્કિટ્સ અને નેટવર્ક્સ", "ઇલેક્ટ્રિકલ માપન સાધનો", "એનાલોગ ઇલેક્ટ્રોનિક્સ"],
                        "term2_subjects": ["ઇલેક્ટ્રિકલ મશીન્સ (AC/DC)", "પાવર સિસ્ટમ્સ ટ્રાન્સમિશન", "સ્વિચગિયર અને પ્રોટેક્શન", "પાવર ઇલેક્ટ્રોનિક્સ"]
                    }
                ]
            },
            {
                "id": "diploma_auto",
                "name": "Diploma in Automobile Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "diploma_auto_en",
                        "name": "Automobile Engineering Polytechnic (English Medium)",
                        "term1_subjects": ["Automobile Engines", "Automotive Chassis & Body", "Heat Power Engineering"],
                        "term2_subjects": ["Transmission Systems", "Vehicle Dynamics", "Automotive Electrical & Electronics", "Servicing & Maintenance"]
                    },
                    {
                        "id": "diploma_auto_gu",
                        "name": "ઓટોમોબાઇલ એન્જિનિયરિંગ ડિપ્લોમા (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["ઓટોમોબાઇલ એન્જિન્સ", "ઓટોમોટિવ ચેસીસ અને બોડી", "હીટ પાવર એન્જિનિયરિંગ"],
                        "term2_subjects": ["ટ્રાન્સમિશન સિસ્ટમ્સ", "વાહન ગતિશાસ્ત્ર (Vehicle Dynamics)", "ઓટોમોટિવ ઇલેક્ટ્રિકલ અને ઇલેક્ટ્રોનિક્સ", "સર્વિસિંગ અને જાળવણી"]
                    }
                ]
            },
            {
                "id": "diploma_chem",
                "name": "Diploma in Chemical Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "diploma_chem_en",
                        "name": "Chemical Polytechnic (English Medium)",
                        "term1_subjects": ["Unit Operations - I", "Fluid Flow Operations", "Chemical Process Calculations"],
                        "term2_subjects": ["Heat Transfer Operations", "Mass Transfer Operations", "Chemical Reaction Engineering", "Petroleum Technology"]
                    },
                    {
                        "id": "diploma_chem_gu",
                        "name": "કેમિકલ એન્જિનિયરિંગ ડિપ્લોમા (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["યુનિટ ઓપરેશન્સ-૧", "ફ્લુઇડ ફ્લો ઓપરેશન્સ", "કેમિકલ પ્રોસેસ ગણતરીઓ"],
                        "term2_subjects": ["હીટ ટ્રાન્સફર ઓપરેશન્સ", "માસ ટ્રાન્સફર ઓપરેશન્સ", "કેમિકલ રિએક્શન એન્જિનિયરિંગ", "પેટ્રોલિયમ ટેકનોલોજી"]
                    }
                ]
            },
            {
                "id": "dpharm",
                "name": "D.Pharm (Diploma in Pharmacy - GTU / PCI)",
                "universities": ['gtu', 'other'],
                "terms": ["Part - I (1st Year)", "Part - II (2nd Year Midterm)"],
                "target_term": "Final D.Pharm Board Examination",
                "streams": [
                    {
                        "id": "dpharm_en",
                        "name": "Diploma in Pharmacy (English Medium - PCI Scheme)",
                        "term1_subjects": ["Pharmaceutics - I", "Pharmaceutical Chemistry - I", "Pharmacognosy", "Human Anatomy & Physiology"],
                        "term2_subjects": ["Pharmaceutics - II", "Pharmacology & Toxicology", "Pharmaceutical Jurisprudence", "Hospital & Clinical Pharmacy"]
                    },
                    {
                        "id": "dpharm_gu",
                        "name": "ડિપ્લોમા ઇન ફાર્મસી (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["ફાર્માસ્યુટિક્સ-૧", "ફાર્માસ્યુટિકલ કેમિસ્ટ્રી-૧", "ફાર્માકોગ્નોસી", "માનવ શરીરરચના અને ક્રિયાશાસ્ત્ર"],
                        "term2_subjects": ["ફાર્માસ્યુટિક્સ-૨", "ફાર્માકોલોજી અને ટોક્સિકોલોજી", "ફાર્માસ્યુટિકલ કાયદાશાસ્ત્ર", "હોસ્પિટલ અને ક્લિનિકલ ફાર્મસી"]
                    }
                ]
            }
        ]
    },
    {
        "id": "college_ug",
        "name": "College / University Undergraduate (UG)",
        "badge": "GTU B.Tech, GU BCA, BBA, B.Com, B.Sc, B.A., Law, Pharmacy",
        "scoring_system": "spi",
        "score_label": "SPI / SGPA (0 - 10)",
        "score_unit": "SPI",
        "max_score": 10.0,
        "courses": [
            # ======================== GTU ENGINEERING (B.Tech / B.E.) ========================
            {
                "id": "btech_aiml",
                "name": "B.Tech / B.E. in Artificial Intelligence & Machine Learning (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "aiml_core_en",
                        "name": "AI & Machine Learning Core (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Machine Learning Foundations", "Python for Artificial Intelligence", "Probability & Linear Algebra for AI", "Data Structures & Algorithms"],
                        "term2_subjects": ["Deep Learning & Neural Networks", "Natural Language Processing (NLP)", "Computer Vision", "Database Systems & Big Data"]
                    },
                    {
                        "id": "aiml_core_gu",
                        "name": "આર્ટિફિશિયલ ઇન્ટેલિજન્સ અને મશીન લર્નિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["મશીન લર્નિંગ ફાઉન્ડેશન (ML Foundations)", "AI માટે પાયથોન પ્રોગ્રામિંગ", "સંભાવના અને લીનિયર અલ્જેબ્રા", "ડેટા સ્ટ્રક્ચર્સ અને અલ્ગોરિધમ્સ"],
                        "term2_subjects": ["ડીપ લર્નિંગ અને ન્યુરલ નેટવર્ક્સ", "નેચરલ લેંગ્વેજ પ્રોસેસિંગ (NLP)", "કોમ્પ્યુટર વિઝન (Computer Vision)", "ડેટાબેઝ સિસ્ટમ્સ અને બિગ ડેટા"]
                    }
                ]
            },
            {
                "id": "btech_cs",
                "name": "B.Tech / B.E. in Computer Science & Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "cs_core_en",
                        "name": "Computer Science & Engineering (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Data Structures & Algorithms", "Database Management Systems", "Discrete Mathematics", "Object Oriented Programming (JAVA/C++)"],
                        "term2_subjects": ["Operating Systems", "Computer Networks", "Theory of Computation", "Design & Analysis of Algorithms"]
                    },
                    {
                        "id": "cs_core_gu",
                        "name": "કોમ્પ્યુટર સાયન્સ એન્ડ એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["ડેટા સ્ટ્રક્ચર્સ અને અલ્ગોરિધમ્સ (DSA)", "ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ્સ (DBMS)", "ડિસ્ક્રીટ મેથેમેટિક્સ (ગણિત)", "ઓબ્જેક્ટ ઓરિએન્ટેડ પ્રોગ્રામિંગ (JAVA)"],
                        "term2_subjects": ["ઓપરેટિંગ સિસ્ટમ્સ (Operating Systems)", "કોમ્પ્યુટર નેટવર્ક્સ (Computer Networks)", "થિયરી ઓફ કમ્પ્યુટેશન (TOC)", "ડિઝાઇન અને અલ્ગોરિધમ્સનું વિશ્લેષણ (DAA)"]
                    }
                ]
            },
            {
                "id": "btech_it",
                "name": "B.Tech / B.E. in Information Technology (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "it_core_en",
                        "name": "Information Technology Core (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Data Structures using C++", "Database Systems & SQL", "Computer Organization & Architecture", "Python Programming"],
                        "term2_subjects": ["Web Technology & Cloud Computing", "Computer Networks", "Operating Systems", "Cyber Security & Cryptography"]
                    },
                    {
                        "id": "it_core_gu",
                        "name": "ઇન્ફોર્મેશન ટેકનોલોજી (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["સી++ દ્વારા ડેટા સ્ટ્રક્ચર્સ", "ડેટાબેઝ સિસ્ટમ્સ અને એસક્યુએલ", "કોમ્પ્યુટર ઓર્ગેનાઈઝેશન અને આર્કિટેક્ચર", "પાયથોન પ્રોગ્રામિંગ"],
                        "term2_subjects": ["વેબ ટેકનોલોજી અને ક્લાઉડ કમ્પ્યુટિંગ", "કોમ્પ્યુટર નેટવર્ક્સ", "ઓપરેટિંગ સિસ્ટમ્સ", "સાયબર સુરક્ષા અને ક્રિપ્ટોગ્રાફી"]
                    }
                ]
            },
            {
                "id": "btech_ds",
                "name": "B.Tech / B.E. in Data Science & Analytics (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "ds_core_en",
                        "name": "Data Science Core (English Medium)",
                        "term1_subjects": ["Applied Statistics & Probability", "Python for Data Science", "Data Structures & Algorithms", "Database Management Systems"],
                        "term2_subjects": ["Big Data Analytics & Spark", "Data Mining & Data Warehousing", "Predictive Analytics & Modelling", "Data Visualization & BI Tools"]
                    },
                    {
                        "id": "ds_core_gu",
                        "name": "ડેટા સાયન્સ એન્ડ એનાલિટિક્સ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["એપ્લાઇડ આંકડાશાસ્ત્ર અને સંભાવના", "ડેટા સાયન્સ માટે પાયથોન", "ડેટા સ્ટ્રક્ચર્સ અને અલ્ગોરિધમ્સ", "ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ"],
                        "term2_subjects": ["બિગ ડેટા એનાલિટિક્સ અને સ્પાર્ક", "ડેટા માઇનિંગ અને વેરહાઉસિંગ", "પ્રેડિક્ટીવ એનાલિટિક્સ અને મોડેલિંગ", "ડેટા વિઝ્યુલાઇઝેશન અને બીઆઈ ટૂલ્સ"]
                    }
                ]
            },
            {
                "id": "btech_cyber",
                "name": "B.Tech / B.E. in Cyber Security & Forensic (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "cyber_core_en",
                        "name": "Cyber Security Core (English Medium)",
                        "term1_subjects": ["Cryptography & Information Security", "Computer Networks", "Operating System Security", "Ethical Hacking Foundations"],
                        "term2_subjects": ["Digital Forensics & Incident Response", "Network Penetration Testing", "Malware Analysis", "Cloud & Web Application Security"]
                    },
                    {
                        "id": "cyber_core_gu",
                        "name": "સાયબર સિક્યુરિટી અને ફોરેન્સિક (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["ક્રિપ્ટોગ્રાફી અને માહિતી સુરક્ષા", "કોમ્પ્યુટર નેટવર્ક્સ", "ઓપરેટિંગ સિસ્ટમ સિક્યુરિટી", "એથિકલ હેકિંગ ફાઉન્ડેશન"],
                        "term2_subjects": ["ડિજિટલ ફોરેન્સિક્સ અને ઇન્સિડેન્ટ રિસ્પોન્સ", "નેટવર્ક પેનિટ્રેશન ટેસ્ટિંગ", "માલવેર એનાલિસિસ", "ક્લાઉડ અને વેબ સિક્યુરિટી"]
                    }
                ]
            },
            {
                "id": "btech_mech",
                "name": "B.Tech / B.E. in Mechanical Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "mech_core_en",
                        "name": "Mechanical Engineering Core (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Engineering Thermodynamics", "Fluid Mechanics & Hydraulic Machines", "Strength of Materials", "Material Science & Metallurgy"],
                        "term2_subjects": ["Kinematics & Dynamics of Machines", "Manufacturing Technology", "Heat & Mass Transfer", "CAD / CAM & Automation"]
                    },
                    {
                        "id": "mech_core_gu",
                        "name": "મિકેનિકલ એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["એન્જિનિયરિંગ થર્મોડાયનેમિક્સ", "ફ્લુઇડ મિકેનિક્સ અને હાઇડ્રોલિક મશીન્સ", "મટીરીયલ્સની મજબૂતાઈ (SOM)", "મટીરીયલ સાયન્સ અને ધાતુશાસ્ત્ર"],
                        "term2_subjects": ["મશીનોનું કાઇનેમેટિક્સ અને ડાયનેમિક્સ", "મેન્યુફેક્ચરિંગ ટેકનોલોજી", "હીટ અને માસ ટ્રાન્સફર", "CAD / CAM અને ઓટોમેશન"]
                    }
                ]
            },
            {
                "id": "btech_civil",
                "name": "B.Tech / B.E. in Civil Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "civil_core_en",
                        "name": "Civil Engineering Core (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Structural Analysis - I", "Geotechnical & Soil Mechanics", "Fluid Mechanics & Hydraulics", "Surveying & Geomatics"],
                        "term2_subjects": ["Concrete Technology", "Transportation & Highway Engineering", "Design of Concrete Structures (RCC)", "Environmental Engineering"]
                    },
                    {
                        "id": "civil_core_gu",
                        "name": "સિવિલ એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["સ્ટ્રક્ચરલ એનાલિસિસ-૧", "જીઓટેકનિકલ અને સોઇલ મિકેનિક્સ", "ફ્લુઇડ મિકેનિક્સ અને હાઇડ્રોલિક્સ", "સર્વેઇંગ અને જીઓમેટિક્સ"],
                        "term2_subjects": ["કોંક્રિટ ટેકનોલોજી", "ટ્રાન્સપોર્ટેશન અને હાઇવે એન્જિનિયરિંગ", "આરસીસી સ્ટ્રક્ચર્સ ડિઝાઇન", "પર્યાવરણ એન્જિનિયરિંગ"]
                    }
                ]
            },
            {
                "id": "btech_ee",
                "name": "B.Tech / B.E. in Electrical Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "ee_core_en",
                        "name": "Electrical Engineering (English Medium)",
                        "term1_subjects": ["Circuit Theory & Network Analysis", "Electrical Machines - I (DC & Transformers)", "Analog & Digital Electronics", "Electromagnetic Fields"],
                        "term2_subjects": ["Power Systems - I", "Control Systems Engineering", "Power Electronics & Drives", "Microcontrollers & Embedded Systems"]
                    },
                    {
                        "id": "ee_core_gu",
                        "name": "ઇલેક્ટ્રિકલ એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["સર્કિટ થિયરી અને નેટવર્ક એનાલિસિસ", "ઇલેક્ટ્રિકલ મશીન્સ-૧ (ડીસી અને ટ્રાન્સફોર્મર)", "એનાલોગ અને ડિજિટલ ઇલેક્ટ્રોનિક્સ", "ઇલેક્ટ્રોમેગ્નેટિક ફીલ્ડ્સ"],
                        "term2_subjects": ["પાવર સિસ્ટમ્સ-૧", "કંટ્રોલ સિસ્ટમ્સ એન્જિનિયરિંગ", "પાવર ઇલેક્ટ્રોનિક્સ અને ડ્રાઇવ્સ", "માઇક્રોકન્ટ્રોલર્સ અને એમ્બેડેડ સિસ્ટમ્સ"]
                    }
                ]
            },
            {
                "id": "btech_ece",
                "name": "B.Tech / B.E. in Electronics & Communication (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "ece_core_en",
                        "name": "Electronics & Communication (English Medium)",
                        "term1_subjects": ["Signals & Systems", "Electronic Circuit Analysis", "Digital Logic Design", "Electromagnetic Waves & Antennas"],
                        "term2_subjects": ["Digital Signal Processing (DSP)", "VLSI Design & Embedded Systems", "Analog & Digital Communication", "Microprocessors & Microcontrollers"]
                    },
                    {
                        "id": "ece_core_gu",
                        "name": "ઇલેક્ટ્રોનિક્સ એન્ડ કોમ્યુનિકેશન (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["સિગ્નલ્સ અને સિસ્ટમ્સ", "ઇલેક્ટ્રોનિક સર્કિટ એનાલિસિસ", "ડિજિટલ લોજિક ડિઝાઇન", "ઇલેક્ટ્રોમેગ્નેટિક વેવ્સ અને એન્ટેના"],
                        "term2_subjects": ["ડિજિટલ સિગ્નલ પ્રોસેસિંગ (DSP)", "વીએલએસઆઈ ડિઝાઇન અને એમ્બેડેડ સિસ્ટમ્સ", "એનાલોગ અને ડિજિટલ કોમ્યુનિકેશન", "માઇક્રોપ્રોસેસર્સ"]
                    }
                ]
            },
            {
                "id": "btech_robotics",
                "name": "B.Tech / B.E. in Robotics & Automation (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "robotics_core_en",
                        "name": "Robotics & Automation Core (English Medium)",
                        "term1_subjects": ["Robot Kinematics & Transforms", "Sensors, Actuators & Signal Conditioning", "Microcontrollers & Embedded C", "Control Engineering"],
                        "term2_subjects": ["Robot Dynamics & Motion Planning", "Industrial Automation & PLC/SCADA", "Computer Vision for Robotics", "Hydraulics, Pneumatics & Autonomous Systems"]
                    },
                    {
                        "id": "robotics_core_gu",
                        "name": "રોબોટિક્સ અને ઓટોમેશન (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["રોબોટ કાઇનેમેટિક્સ", "સેન્સર્સ અને એક્ટ્યુએટર્સ", "માઇક્રોકન્ટ્રોલર્સ અને એમ્બેડેડ સી", "કંટ્રોલ એન્જિનિયરિંગ"],
                        "term2_subjects": ["રોબોટ ડાયનેમિક્સ અને મોશન પ્લાનિંગ", "ઔદ્યોગિક ઓટોમેશન અને પીએલસી/સ્કાડા", "રોબોટિક્સ માટે કોમ્પ્યુટર વિઝન", "હાઇડ્રોલિક્સ અને ઓટોનોમસ સિસ્ટમ્સ"]
                    }
                ]
            },
            {
                "id": "btech_chem",
                "name": "B.Tech / B.E. in Chemical Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "chem_core_en",
                        "name": "Chemical Engineering Core (English Medium)",
                        "term1_subjects": ["Chemical Process Calculations", "Fluid Flow Operations", "Chemical Engineering Thermodynamics - I", "Mechanical Operations"],
                        "term2_subjects": ["Heat Transfer Operations", "Mass Transfer Operations - I", "Chemical Reaction Engineering", "Process Instrumentation & Dynamics"]
                    },
                    {
                        "id": "chem_core_gu",
                        "name": "કેમિકલ એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["કેમિકલ પ્રોસેસ ગણતરીઓ", "ફ્લુઇડ ફ્લો ઓપરેશન્સ", "થર્મોડાયનેમિક્સ-૧", "મિકેનિકલ ઓપરેશન્સ"],
                        "term2_subjects": ["હીટ ટ્રાન્સફર ઓપરેશન્સ", "માસ ટ્રાન્સફર ઓપરેશન્સ-૧", "કેમિકલ રિએક્શન એન્જિનિયરિંગ", "પ્રોસેસ ઇન્સ્ટ્રુમેન્ટેશન"]
                    }
                ]
            },
            {
                "id": "btech_biotech",
                "name": "B.Tech in Biotechnology Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "biotech_core_en",
                        "name": "Biotechnology Core (English Medium)",
                        "term1_subjects": ["Microbiology & Immunology", "Biochemistry & Cell Biology", "Bioprocess Calculations", "Molecular Biology"],
                        "term2_subjects": ["Genetic Engineering", "Bioprocess Engineering & Bioreactors", "Immunotechnology", "Bioinformatics & Computational Biology"]
                    },
                    {
                        "id": "biotech_core_gu",
                        "name": "બાયોટેકનોલોજી એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["માઇક્રોબાયોલોજી અને ઇમ્યુનોલોજી", "બાયોકેમિસ્ટ્રી અને સેલ બાયોલોજી", "બાયોપ્રોસેસ ગણતરીઓ", "મોલેક્યુલર બાયોલોજી"],
                        "term2_subjects": ["જિનેટિક એન્જિનિયરિંગ", "બાયોપ્રોસેસ એન્જિનિયરિંગ અને બાયોરિએક્ટર્સ", "ઇમ્યુનોટેકનોલોજી", "બાયોઇન્ફોર્મેટિક્સ"]
                    }
                ]
            },
            {
                "id": "btech_aero",
                "name": "B.Tech in Aerospace Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Previous Semester (e.g. Sem 3)", "Current Completed Semester (e.g. Sem 4)"],
                "target_term": "Upcoming Semester SPI (e.g. Sem 5)",
                "streams": [
                    {
                        "id": "aero_core_en",
                        "name": "Aerospace Engineering Core (English Medium)",
                        "term1_subjects": ["Incompressible Aerodynamics", "Aircraft Structures - I", "Aircraft Materials & Metallurgy", "Engineering Thermodynamics"],
                        "term2_subjects": ["Compressible Aerodynamics & Gas Dynamics", "Aerospace Propulsion", "Flight Mechanics & Aircraft Stability", "Avionics Systems"]
                    },
                    {
                        "id": "aero_core_gu",
                        "name": "એરોસ્પેસ એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["એરોડાયનેમિક્સ-૧", "એરક્રાફ્ટ સ્ટ્રક્ચર્સ-૧", "એરક્રાફ્ટ મટીરીયલ્સ અને ધાતુશાસ્ત્ર", "એન્જિનિયરિંગ થર્મોડાયનેમિક્સ"],
                        "term2_subjects": ["ગેસ ડાયનેમિક્સ", "એરોસ્પેસ પ્રપલ્શન (Propulsion)", "ફ્લાઇટ મિકેનિક્સ અને સ્ટેબિલિટી", "એવિઓનિક્સ સિસ્ટમ્સ"]
                    }
                ]
            },

            # ======================== GUJARAT UNIVERSITY UG DEGREES ========================
            {
                "id": "gu_bca",
                "name": "BCA (Bachelor of Computer Applications - Gujarat University Scheme)",
                "universities": ["gu"],
                "terms": ["Semester 3", "Semester 4"],
                "target_term": "Semester 5 SGPA",
                "streams": [
                    {
                        "id": "gu_bca_en",
                        "name": "BCA General Curriculum (English Medium - GU CBCS)",
                        "term1_subjects": [
                            "CC201 - Advanced C Programming (3 Credits)",
                            "CC202 - Web Designing & Client Scripting (3 Credits)",
                            "CC203 - Database Management System (3 Credits)",
                            "CC204 - Software Engineering Fundamentals (3 Credits)",
                            "CC205 - Practicals-Advanced C (3 Credits)",
                            "CC206 - Practicals-Web & DBMS (3 Credits)"
                        ],
                        "term2_subjects": [
                            "CC208 - Data Base Management System-II (3 Credits)",
                            "CC209 - System Analysis, QA & Testing (3 Credits)",
                            "CC210 - Core Java (3 Credits)",
                            "CC211 - E-Commerce (3 Credits)",
                            "CC212 - Practicals-DBMS-II (3 Credits)",
                            "CC213 - Practicals-Visual & Windows Prog. (3 Credits)",
                            "CC214 - Practicals-Core Java (3 Credits)",
                            "FC202 - Foundation Course (2 Credits)",
                            "EC202 - Elective Course (2 Credits)"
                        ]
                    },
                    {
                        "id": "gu_bca_gu",
                        "name": "બીસીએ અભ્યાસક્રમ (ગુજરાતી માધ્યમ - ગુજરાત યુનિવર્સિટી CBCS)",
                        "term1_subjects": [
                            "CC201 - એડવાન્સ્ડ સી પ્રોગ્રામિંગ (3 Credits)",
                            "CC202 - વેબ ડિઝાઇનિંગ અને ક્લાયન્ટ સ્ક્રિપ્ટીંગ (3 Credits)",
                            "CC203 - ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ (3 Credits)",
                            "CC204 - સોફ્ટવેર એન્જિનિયરિંગના સિદ્ધાંતો (3 Credits)",
                            "CC205 - પ્રાયોગિક: એડવાન્સ્ડ સી પ્રેક્ટિકલ (3 Credits)",
                            "CC206 - પ્રાયોગિક: વેબ અને ડીબીએમએસ (3 Credits)"
                        ],
                        "term2_subjects": [
                            "CC208 - ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ-૨ (3 Credits)",
                            "CC209 - સિસ્ટમ એનાલિસિસ અને ગુણવત્તા ચકાસણી (3 Credits)",
                            "CC210 - કોર જાવા પ્રોગ્રામિંગ (3 Credits)",
                            "CC211 - ઈ-કોમર્સ ટેકનોલોજી (3 Credits)",
                            "CC212 - પ્રાયોગિક: ડીબીએમએસ-૨ પ્રેક્ટિકલ (3 Credits)",
                            "CC213 - પ્રાયોગિક: વિઝ્યુઅલ અને વિન્ડોઝ પ્રોગ્રામિંગ (3 Credits)",
                            "CC214 - પ્રાયોગિક: કોર જાવા પ્રેક્ટિકલ (3 Credits)",
                            "FC202 - ફાઉન્ડેશન અભ્યાસક્રમ (2 Credits)",
                            "EC202 - વૈકલ્પિક વિષય (2 Credits)"
                        ]
                    }
                ]
            },
            {
                "id": "gu_bba",
                "name": "BBA (Bachelor of Business Administration - Gujarat University)",
                "universities": ["gu"],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_bba_en",
                        "name": "BBA General (English Medium - Gujarat University)",
                        "term1_subjects": ["Principles of Management", "Financial Accounting 1", "Business Communication", "Micro Economics"],
                        "term2_subjects": ["Marketing Management", "Cost Accounting", "Business Statistics", "Macro Economics"]
                    },
                    {
                        "id": "gu_bba_gu",
                        "name": "બીબીએ સામાન્ય અભ્યાસક્રમ (ગુજરાતી માધ્યમ - ગુજરાત યુનિવર્સિટી)",
                        "term1_subjects": ["સંચાલનના સિદ્ધાંતો (Principles of Management)", "નાણાકીય હિસાબી પદ્ધતિ-૧ (Financial Accounting 1)", "ધંધાકીય પ્રત્યાયન (Business Communication)", "એકમલક્ષી અર્થશાસ્ત્ર (Micro Economics)"],
                        "term2_subjects": ["બજાર સંચાલન (Marketing Management)", "પડતર હિસાબી પદ્ધતિ (Cost Accounting)", "ધંધાકીય આંકડાશાસ્ત્ર (Business Statistics)", "સમગ્રલક્ષી અર્થશાસ્ત્ર (Macro Economics)"]
                    }
                ]
            },
            {
                "id": "gu_bcom",
                "name": "B.Com (Bachelor of Commerce - Gujarat University)",
                "universities": ["gu"],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_bcom_en",
                        "name": "B.Com General (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": ["Accountancy 1 (Financial Accounts)", "Commercial Communication", "Business Economics", "General English"],
                        "term2_subjects": ["Accountancy 2 (Special Accounts)", "Business Law", "Company Administration", "Banking Operations"]
                    },
                    {
                        "id": "gu_bcom_gu",
                        "name": "બી.કોમ સામાન્ય (ગુજરાતી માધ્યમ - Gujarati Medium)",
                        "term1_subjects": ["નામાનાં મૂળતત્ત્વો - ૧ (Financial Accounts)", "વાણિજ્ય સંચાર (Commercial Communication)", "ધંધાકીય અર્થશાસ્ત્ર (Business Economics)", "અંગ્રેજી (General English)"],
                        "term2_subjects": ["નામાનાં મૂળતત્ત્વો - ૨ (Accountancy 2)", "વેપારી કાયદો (Business Law)", "કંપની વહીવટ (Company Admin)", "બેંકિંગ વ્યવહાર અને સિદ્ધાંતો"]
                    }
                ]
            },
            {
                "id": "gu_bsc_it_cs",
                "name": "B.Sc in Information Technology / Computer Science (Gujarat University)",
                "universities": ["gu"],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_bsc_it_cs_en",
                        "name": "B.Sc IT & CS (English Medium - GU)",
                        "term1_subjects": ["Programming in C", "Digital Electronics and Logic Gates", "Discrete Mathematics", "Communication Skills"],
                        "term2_subjects": ["Data Structures and Algorithms", "Database Management Systems", "Python Programming", "Computer Networks"]
                    },
                    {
                        "id": "gu_bsc_it_cs_gu",
                        "name": "બી.એસસી આઈટી અને કોમ્પ્યુટર સાયન્સ (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["સી પ્રોગ્રામિંગ (Programming in C)", "ડિજિટલ ઇલેક્ટ્રોનિક્સ અને લોજિક ગેટ્સ", "ડિસ્ક્રીટ ગણિત (Discrete Maths)", "પ્રત્યાયન કૌશલ્ય (Communication Skills)"],
                        "term2_subjects": ["ડેટા સ્ટ્રક્ચર્સ અને અલ્ગોરિધમ્સ", "ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ (DBMS)", "પાયથોન પ્રોગ્રામિંગ", "કોમ્પ્યુટર નેટવર્ક્સ"]
                    }
                ]
            },
            {
                "id": "gu_ba",
                "name": "B.A. (Bachelor of Arts / Humanities - Gujarat University)",
                "universities": ["gu"],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_ba_psych_gu",
                        "name": "બી.એ મનોવિજ્ઞાન — Psychology Principal (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["સામાન્ય મનોવિજ્ઞાનના મૂળતત્ત્વો (4 Credits)", "માનવ વિકાસનું મનોવિજ્ઞાન (4 Credits)", "પ્રાયોગિક મનોવિજ્ઞાન લેબ પ્રેક્ટિકલ (4 Credits)", "મૂળભૂત અંગ્રેજી / કોમ્યુનિકેશન (4 Credits)"],
                        "term2_subjects": ["સામાજિક મનોવિજ્ઞાનના પાયા (4 Credits)", "શારીરિક મનોવિજ્ઞાન અને ચેતાતંત્ર (4 Credits)", "મનોવૈજ્ઞાનિક માપન અને કસોટીઓ (4 Credits)", "પર્યાવરણ અને સમાજ (4 Credits)"]
                    },
                    {
                        "id": "gu_ba_psych_en",
                        "name": "B.A. Psychology — Psychology Principal (English Medium - GU)",
                        "term1_subjects": ["Fundamentals of General Psychology (4 Credits)", "Developmental Psychology (4 Credits)", "Experimental Psychology Lab Practicals (4 Credits)", "Foundation English (4 Credits)"],
                        "term2_subjects": ["Social Psychology & Human Relations (4 Credits)", "Physiological Psychology (4 Credits)", "Psychological Measurement & Testing (4 Credits)", "Environmental Studies (4 Credits)"]
                    },
                    {
                        "id": "gu_ba_psych_hi",
                        "name": "बी.ए मनोविज्ञान — Psychology Principal (हिन्दी माध्यम - GU)",
                        "term1_subjects": ["सामान्य मनोविज्ञान के मूल तत्व (4 Credits)", "मानव विकास का मनोविज्ञान (4 Credits)", "प्रायोगिक मनोविज्ञान प्रैक्टिकल (4 Credits)", "आधारभूत अंग्रेजी (4 Credits)"],
                        "term2_subjects": ["सामाजिक मनोविज्ञान (4 Credits)", "शरीर क्रियात्मक मनोविज्ञान (4 Credits)", "मनोवैज्ञानिक मापन एवं परीक्षण (4 Credits)", "पर्यावरण अध्ययन (4 Credits)"]
                    },
                    {
                        "id": "gu_ba_en",
                        "name": "B.A. English Literature & Criticism (English Medium - GU)",
                        "term1_subjects": ["Introduction to English Literature (4 Credits)", "Indian History - I (4 Credits)", "Introduction to Psychology (4 Credits)", "Principles of Sociology (4 Credits)"],
                        "term2_subjects": ["Elizabethan & Romantic Poetry (4 Credits)", "Indian History - II (4 Credits)", "Social Psychology (4 Credits)", "Developmental Economics (4 Credits)"]
                    },
                    {
                        "id": "gu_ba_gu",
                        "name": "બી.એ ગુજરાતી સાહિત્ય (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["મધ્યકાલીન ગુજરાતી સાહિત્ય (4 Credits)", "ભારતનો સાંસ્કૃતિક ઇતિહાસ (4 Credits)", "મનોવિજ્ઞાન પરિચય (4 Credits)", "સમાજશાસ્ત્રના સિદ્ધાંતો (4 Credits)"],
                        "term2_subjects": ["અર્વાચીન ગુજરાતી પદ્ય-ગદ્ય (4 Credits)", "ગુજરાતનો ઇતિહાસ (4 Credits)", "સામાજિક મનોવિજ્ઞાન (4 Credits)", "ગુજરાતી લોકસાહિત્ય (4 Credits)"]
                    },
                    {
                        "id": "gu_ba_hi",
                        "name": "बी.ए हिन्दी साहित्य — Hindi Literature (हिन्दी माध्यम - GU)",
                        "term1_subjects": ["हिन्दी साहित्य का आदिकाल एवं भक्तिकाल (4 Credits)", "भारतीय संस्कृति का इतिहास (4 Credits)", "मनोविज्ञान परिचय (4 Credits)", "समाजशास्त्र के सिद्धांत (4 Credits)"],
                        "term2_subjects": ["आधुनिक हिन्दी कविता एवं गद्य (4 Credits)", "भारतीय इतिहास भाग-२ (4 Credits)", "सामाजिक मनोविज्ञान (4 Credits)", "प्रयोजनमूलक हिन्दी (4 Credits)"]
                    },
                    {
                        "id": "gu_ba_eco",
                        "name": "બી.એ અર્થશાસ્ત્ર — B.A. Economics (Dual Medium - GU)",
                        "term1_subjects": ["Microeconomics - I (4 Credits)", "Indian Economy Dynamics (4 Credits)", "Economic Statistics (4 Credits)", "Foundation English (4 Credits)"],
                        "term2_subjects": ["Macroeconomics - I (4 Credits)", "Money & Banking Systems (4 Credits)", "Public Finance Fundamentals (4 Credits)", "Development Economics (4 Credits)"]
                    },
                    {
                        "id": "gu_ba_soc",
                        "name": "બી.એ સમાજશાસ્ત્ર — B.A. Sociology (Dual Medium - GU)",
                        "term1_subjects": ["Introduction to Sociology (4 Credits)", "Indian Society & Culture (4 Credits)", "Social Institutions (4 Credits)", "Foundation Studies (4 Credits)"],
                        "term2_subjects": ["Sociological Thinkers (4 Credits)", "Social Problems in India (4 Credits)", "Social Research Methods (4 Credits)", "Rural Sociology (4 Credits)"]
                    }
                ]
            },
            {
                "id": "gu_bed",
                "name": "B.Ed (Bachelor of Education - Gujarat University)",
                "universities": ["gu"],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_bed_en",
                        "name": "B.Ed Education Curriculum (English Medium - GU)",
                        "term1_subjects": [
                            "Philosophical & Sociological Perspectives of Education (4 Credits)",
                            "Psychology of the Learner & Learning Process (4 Credits)",
                            "Pedagogy of School Subject - I (4 Credits)",
                            "ICT in Education & Learning Resources (4 Credits)",
                            "School Internship & Teaching Practice - I (4 Credits)"
                        ],
                        "term2_subjects": [
                            "Curriculum Development & Assessment for Learning (4 Credits)",
                            "Pedagogy of School Subject - II (4 Credits)",
                            "Inclusive Education & Gender Sensitization (4 Credits)",
                            "Educational Management & School Organization (4 Credits)",
                            "School Internship & Teaching Practice - II (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_bed_gu",
                        "name": "બી.એડ શિક્ષણ શાસ્ત્ર (ગુજરાતી માધ્યમ - ગુજરાત યુનિવર્સિટી)",
                        "term1_subjects": [
                            "શિક્ષણના દાર્શનિક અને સામાજિક પાયા (4 Credits)",
                            "અધ્યેતાનું બાળ મનોવિજ્ઞાન અને અધ્યયન (4 Credits)",
                            "શાળા વિષય શિક્ષણ પદ્ધતિ-૧ (4 Credits)",
                            "શિક્ષણમાં માહિતી સંચાર ટેકનોલોજી (ICT) (4 Credits)",
                            "પ્રાયોગિક પાઠ અને શાળા ઇન્ટર્નશિપ-૧ (4 Credits)"
                        ],
                        "term2_subjects": [
                            "અભ્યાસક્રમ વિકાસ અને મૂલ્યાંકન પદ્ધતિ (4 Credits)",
                            "શાળા વિષય શિક્ષણ પદ્ધતિ-૨ (4 Credits)",
                            "સમાવેશી શિક્ષણ અને મૂલ્ય શિક્ષણ (4 Credits)",
                            "શૈક્ષણિક સંચાલન અને શાળા વ્યવસ્થાપન (4 Credits)",
                            "પ્રાયોગિક પાઠ અને શાળા ઇન્ટર્નશિપ-૨ (4 Credits)"
                        ]
                    }
                ]
            },
            {
                "id": "bsc_pcm",
                "name": "B.Sc in Pure Sciences (Physics, Chemistry, Mathematics - PCM)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "pcm_en",
                        "name": "PCM Science Track (English Medium)",
                        "term1_subjects": ["Mechanics & General Physics", "Inorganic & Organic Chemistry - I", "Calculus & Analytical Geometry", "Communication English"],
                        "term2_subjects": ["Electricity & Magnetism", "Physical & Organic Chemistry - II", "Differential Equations & Vector Analysis", "Environmental Science"]
                    },
                    {
                        "id": "pcm_gu",
                        "name": "બી.એસસી શુદ્ધ વિજ્ઞાન પ્રવાહ (ભૌતિક, રસાયણ, ગણિત - ગુજરાતી માધ્યમ)",
                        "term1_subjects": ["યાંત્રિકશાસ્ત્ર અને સામાન્ય ભૌતિક વિજ્ઞાન", "અકાર્બનિક અને કાર્બનિક રસાયણ-૧", "કલનશાસ્ત્ર (Calculus) અને ભૂમિતિ", "અંગ્રેજી પ્રત્યાયન"],
                        "term2_subjects": ["વીજળી અને ચુંબકત્વ (Electricity & Magnetism)", "ભૌતિક અને કાર્બનિક રસાયણ-૨", "વિકલ સમીકરણો અને સદિશ વિશ્લેષણ", "પર્યાવરણ વિજ્ઞાન"]
                    }
                ]
            },
            {
                "id": "bpharm",
                "name": "B.Pharm (Bachelor of Pharmacy - GTU & GU / PCI Scheme)",
                "universities": ['gtu', 'gu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "bpharm_en",
                        "name": "Pharmacy Curriculum (English Medium - PCI Scheme)",
                        "term1_subjects": ["Pharmaceutics - I", "Pharmaceutical Chemistry", "Human Anatomy & Physiology - I", "Pharmaceutical Analysis"],
                        "term2_subjects": ["Pharmacology & Toxicology", "Pharmacognosy & Phytochemistry", "Biochemistry", "Pathophysiology"]
                    },
                    {
                        "id": "bpharm_gu",
                        "name": "બેચલર ઓફ ફાર્મસી (ગુજરાતી માધ્યમ - GTU/GU PCI સ્કીમ)",
                        "term1_subjects": ["ફાર્માસ્યુટિક્સ-૧", "ફાર્માસ્યુટિકલ કેમિસ્ટ્રી", "માનવ શરીરરચના અને ક્રિયાશાસ્ત્ર-૧", "ફાર્માસ્યુટિકલ એનાલિસિસ"],
                        "term2_subjects": ["ફાર્માકોલોજી અને ટોક્સિકોલોજી", "ફાર્માકોગ્નોસી", "બાયોકેમિસ્ટ્રી", "પેથોફિઝિયોલોજી"]
                    }
                ]
            },
            {
                "id": "bpt",
                "name": "BPT (Bachelor of Physiotherapy - GU)",
                "universities": ['gu', 'other'],
                "terms": ["Year 1 / Midterm", "Year 2 Pre-Annual"],
                "target_term": "Annual BPT Professional Examination",
                "streams": [
                    {
                        "id": "bpt_en",
                        "name": "Physiotherapy Clinical Curriculum (English Medium)",
                        "term1_subjects": ["Human Anatomy (Gross & Histology)", "Human Physiology", "Biochemistry", "General Psychology"],
                        "term2_subjects": ["Biomechanics & Kinesiology", "Exercise Therapy - I", "Electrotherapy - I", "Pharmacology & Pathology"]
                    },
                    {
                        "id": "bpt_gu",
                        "name": "ફિઝિયોથેરાપી અભ્યાસક્રમ (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["માનવ શરીરરચના (Anatomy)", "માનવ ક્રિયાશાસ્ત્ર (Physiology)", "બાયોકેમિસ્ટ્રી", "સામાન્ય મનોવિજ્ઞાન"],
                        "term2_subjects": ["બાયોમિકેનિક્સ", "કસરત ઉપચાર-૧ (Exercise Therapy)", "ઇલેક્ટ્રોથેરાપી-૧", "ફાર્માકોલોજી અને પેથોલોજી"]
                    }
                ]
            },
            {
                "id": "bsc_nursing",
                "name": "B.Sc Nursing (GU / INC Scheme)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1 / Midterm", "Semester 2 / Pre-Annual"],
                "target_term": "Final Professional Examination",
                "streams": [
                    {
                        "id": "nursing_en",
                        "name": "Nursing Curriculum (English Medium - INC Scheme)",
                        "term1_subjects": ["Applied Anatomy & Physiology", "Applied Sociology & Psychology", "Nursing Foundation - I", "First Aid"],
                        "term2_subjects": ["Applied Biochemistry & Nutrition", "Nursing Foundation - II", "Health/Nursing Informatics", "Medical-Surgical Nursing - I"]
                    },
                    {
                        "id": "nursing_gu",
                        "name": "નર્સિંગ અભ્યાસક્રમ (ગુજરાતી માધ્યમ - GU સ્કીમ)",
                        "term1_subjects": ["શરીરરચના અને ક્રિયાશાસ્ત્ર", "સમાજશાસ્ત્ર અને મનોવિજ્ઞાન", "નર્સિંગ ફાઉન્ડેશન-૧", "પ્રાથમિક સારવાર (First Aid)"],
                        "term2_subjects": ["બાયોકેમિસ્ટ્રી અને પોષણ", "નર્સિંગ ફાઉન્ડેશન-૨", "નર્સિંગ ઇન્ફોર્મેટિક્સ", "મેડિકલ-સર્જિકલ નર્સિંગ-૧"]
                    }
                ]
            },
            {
                "id": "bmlt",
                "name": "BMLT (Bachelor of Medical Laboratory Technology - GU)",
                "universities": ['gu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester Professional Examination",
                "streams": [
                    {
                        "id": "bmlt_en",
                        "name": "Medical Laboratory Technology (English Medium)",
                        "term1_subjects": ["Human Anatomy & Physiology", "Clinical Biochemistry - I", "General Microbiology", "Hematology - I"],
                        "term2_subjects": ["Clinical Pathology", "Systemic Bacteriology", "Hematology - II & Blood Banking", "Immunology & Serology"]
                    },
                    {
                        "id": "bmlt_gu",
                        "name": "મેડિકલ લેબોરેટરી ટેકનોલોજી (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["માનવ શરીર રચના", "ક્લિનિકલ બાયોકેમિસ્ટ્રી-૧", "સામાન્ય માઇક્રોબાયોલોજી", "હેમેટોલોજી-૧"],
                        "term2_subjects": ["ક્લિનિકલ પેથોલોજી", "બેક્ટેરિયોલોજી", "હેમેટોલોજી-૨ અને બ્લડ બેંકિંગ", "ઇમ્યુનોલોજી"]
                    }
                ]
            },
            {
                "id": "bsc_agri",
                "name": "B.Sc (Hons) Agriculture (ICAR Scheme)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "agri_en",
                        "name": "Agricultural Sciences (English Medium - ICAR Scheme)",
                        "term1_subjects": ["Fundamentals of Agronomy", "Fundamentals of Soil Science", "Fundamentals of Genetics", "Agricultural Meteorology"],
                        "term2_subjects": ["Fundamentals of Plant Pathology", "Fundamentals of Entomology", "Crop Physiology", "Agricultural Economics"]
                    },
                    {
                        "id": "agri_gu",
                        "name": "કૃષિ વિજ્ઞાન અભ્યાસક્રમ (ગુજરાતી માધ્યમ - ICAR સ્કીમ)",
                        "term1_subjects": ["કૃષિ વિજ્ઞાનના મૂળતત્વો (Agronomy)", "જમીન વિજ્ઞાન (Soil Science)", "આનુવંશિકતા વિજ્ઞાન (Genetics)", "કૃષિ હવામાનશાસ્ત્ર"],
                        "term2_subjects": ["વનસ્પતિ રોગ વિજ્ઞાન (Plant Pathology)", "કીટક વિજ્ઞાન (Entomology)", "પાક શરીરક્રિયાશાસ્ત્ર (Crop Physiology)", "કૃષિ અર્થશાસ્ત્ર"]
                    }
                ]
            },
            {
                "id": "ballb",
                "name": "BA LLB / BBA LLB (5-Year Integrated Law - BCI & GU)",
                "universities": ['gu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester SPI",
                "streams": [
                    {
                        "id": "ballb_en",
                        "name": "Integrated Legal Studies (English Medium)",
                        "term1_subjects": ["Law of Torts & Consumer Protection", "Constitutional Law - I", "Legal Methods & Systems", "Political Science / Management - I"],
                        "term2_subjects": ["Law of Contracts - I", "Constitutional Law - II", "Family Law - I (Hindu Law)", "Jurisprudence & Legal Theory"]
                    },
                    {
                        "id": "ballb_gu",
                        "name": "સંકલિત કાયદાશાસ્ત્ર (ગુજરાતી માધ્યમ - BCI & GU સ્કીમ)",
                        "term1_subjects": ["અપકૃત્ય કાયદો અને ગ્રાહક સુરક્ષા (Law of Torts)", "બંધારણીય કાયદો-૧", "કાનૂની પદ્ધતિઓ", "રાજ્યશાસ્ત્ર / સંચાલન-૧"],
                        "term2_subjects": ["કરાર કાયદો-૧ (Law of Contracts)", "બંધારણીય કાયદો-૨", "કૌટુંબિક કાયદો-૧ (હિન્દુ લો)", "ન્યાયશાસ્ત્ર અને કાનૂની સિદ્ધાંત"]
                    }
                ]
            },
            {
                "id": "llb",
                "name": "LLB (3-Year Bachelor of Laws - GU)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "llb_en",
                        "name": "Bachelor of Laws Core (English Medium)",
                        "term1_subjects": ["Constitutional Law - I", "Law of Contract", "Law of Crimes (IPC)", "Law of Torts"],
                        "term2_subjects": ["Constitutional Law - II", "Special Contracts", "Criminal Procedure Code (CrPC)", "Public International Law"]
                    },
                    {
                        "id": "llb_gu",
                        "name": "બેચલર ઓફ લોઝ (ગુજરાતી માધ્યમ - ગુજરાત યુનિવર્સિટી)",
                        "term1_subjects": ["બંધારણીય કાયદો-૧", "કરારનો કાયદો", "ગુનાઓનો કાયદો (ભારતીય દંડ સંહિતા - IPC)", "અપકૃત્યનો કાયદો (Torts)"],
                        "term2_subjects": ["બંધારણીય કાયદો-૨", "વિશેષ કરારો", "ફોજદારી કાર્યરીતિ સંહિતા (CrPC)", "આંતરરાષ્ટ્રીય કાયદો"]
                    }
                ]
            },
            {
                "id": "barch",
                "name": "B.Arch (Bachelor of Architecture - COA Scheme)",
                "universities": ['gu', 'other'],
                "terms": ["Previous Semester (Sem N-1)", "Current Completed Semester (Sem N)"],
                "target_term": "Upcoming Semester Jury & SPI",
                "streams": [
                    {
                        "id": "barch_en",
                        "name": "Architectural Design Core (English Medium)",
                        "term1_subjects": ["Architectural Design Studio - I", "Building Materials & Construction - I", "History of Architecture - I", "Architectural Graphics"],
                        "term2_subjects": ["Architectural Design Studio - II", "Building Construction & Structure - II", "Climatology & Environmental Studies", "Structural Mechanics"]
                    },
                    {
                        "id": "barch_gu",
                        "name": "આર્કિટેક્ચર ડિઝાઇન (ગુજરાતી માધ્યમ - COA સ્કીમ)",
                        "term1_subjects": ["આર્કિટેક્ચરલ ડિઝાઇન સ્ટુડિયો-૧", "બિલ્ડિંગ મટીરીયલ્સ અને કન્સ્ટ્રક્શન-૧", "સ્થાપત્યનો ઇતિહાસ-૧", "આર્કિટેક્ચરલ ગ્રાફિક્સ"],
                        "term2_subjects": ["આર્કિટેક્ચરલ ડિઝાઇન સ્ટુડિયો-૨", "બિલ્ડિંગ કન્સ્ટ્રક્શન અને સ્ટ્રક્ચર-૨", "આબોહવાશાસ્ત્ર અને પર્યાવરણ", "સ્ટ્રક્ચરલ મિકેનિક્સ"]
                    }
                ]
            },
            {
                "id": "bdes",
                "name": "B.Des (Bachelor of Design - Fashion, UI/UX, Interior)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 Jury & SPI",
                "streams": [
                    {
                        "id": "bdes_en",
                        "name": "Design & Visual Communication (English Medium)",
                        "term1_subjects": ["Design Fundamentals & Visual Principles", "Drawing & Sketching", "Geometry & Color Theory", "Material Exploration"],
                        "term2_subjects": ["User Interface (UI) / Spatial Design", "Digital Visualization (Figma/Adobe/CAD)", "Design Thinking & Ethnography", "Typography & Layout"]
                    },
                    {
                        "id": "bdes_gu",
                        "name": "ડિઝાઇન અને વિઝ્યુઅલ કોમ્યુનિકેશન (ગુજરાતી માધ્યમ)",
                        "term1_subjects": ["ડિઝાઇનના મૂળતત્વો", "ડ્રોઇંગ અને સ્કેચિંગ", "રંગ સિદ્ધાંત અને ભૂમિતિ", "મટીરીયલ એક્સપ્લોરેશન"],
                        "term2_subjects": ["યુઝર ઇન્ટરફેસ (UI) ડિઝાઇન", "ડિજિટલ વિઝ્યુલાઇઝેશન", "ડિઝાઇન થિંકિંગ", "ટાઇપોગ્રાફી અને લેઆઉટ"]
                    }
                ]
            },
            {
                "id": "bjmc",
                "name": "BJMC (Journalism & Mass Communication - GU)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "bjmc_en",
                        "name": "Journalism & Media Studies (English Medium)",
                        "term1_subjects": ["Introduction to Communication", "Print Journalism & Reporting", "Media Laws & Ethics", "History of Media"],
                        "term2_subjects": ["Broadcast Journalism (Radio & TV)", "Digital Media & Online Journalism", "Advertising & Public Relations", "Editing & News Production"]
                    },
                    {
                        "id": "bjmc_gu",
                        "name": "પત્રકારત્વ અને જનસંચાર (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["સંચારનો પરિચય (Communication)", "પ્રિન્ટ પત્રકારત્વ અને રિપોર્ટિંગ", "મીડિયા કાયદા અને નીતિશાસ્ત્ર", "મીડિયાનો ઇતિહાસ"],
                        "term2_subjects": ["પ્રસારણ પત્રકારત્વ (રેડિયો અને ટીવી)", "ડિજિટલ મીડિયા અને ઓનલાઇન પત્રકારત્વ", "જાહેરાત અને જનસંપર્ક (PR)", "સંપાદન અને સમાચાર નિર્માણ"]
                    }
                ]
            },
            {
                "id": "bhm",
                "name": "BHM / B.Sc in Hospitality & Hotel Management",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "bhm_en",
                        "name": "Hotel Management Core (English Medium)",
                        "term1_subjects": ["Food Production Foundation - I", "Food & Beverage Service - I", "Front Office Operations - I", "Housekeeping Operations - I"],
                        "term2_subjects": ["Food Production Foundation - II", "Food & Beverage Service - II", "Hotel Accounting & Costing", "Hospitality Communication"]
                    },
                    {
                        "id": "bhm_gu",
                        "name": "હોટેલ મેનેજમેન્ટ કોર (ગુજરાતી માધ્યમ)",
                        "term1_subjects": ["ફૂડ પ્રોડક્શન ફાઉન્ડેશન-૧", "ફૂડ એન્ડ બેવરેજ સર્વિસ-૧", "ફ્રન્ટ ઓફિસ ઓપરેશન્સ-૧", "હાઉસકીપિંગ ઓપરેશન્સ-૧"],
                        "term2_subjects": ["ફૂડ પ્રોડક્શન ફાઉન્ડેશન-૨", "ફૂડ એન્ડ બેવરેજ સર્વિસ-૨", "હોટેલ એકાઉન્ટિંગ", "હોસ્પિટાલિટી કોમ્યુનિકેશન"]
                    }
                ]
            },

            # ======================== GENERAL COURSES (OTHER UNIVERSITIES) ========================
            {
                "id": "bca",
                "name": "BCA (Bachelor of Computer Applications - Universal)",
                "universities": ['other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "general",
                        "name": "General BCA Curriculum",
                        "term1_subjects": ["Programming in C", "Database Management Systems", "Computer Architecture", "Mathematics & Statistics"],
                        "term2_subjects": ["Data Structures using C++", "Web Technologies & JavaScript", "Software Engineering", "Operating Systems"]
                    }
                ]
            },
            {
                "id": "bba",
                "name": "BBA (Bachelor of Business Administration - Universal)",
                "universities": ['other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "general",
                        "name": "Business Administration Core",
                        "term1_subjects": ["Principles of Management", "Financial Accounting", "Microeconomics", "Business Communication"],
                        "term2_subjects": ["Marketing Management", "Macroeconomics", "Organizational Behaviour", "Business Statistics"]
                    }
                ]
            },
            {
                "id": "bcom",
                "name": "B.Com (Bachelor of Commerce - Universal)",
                "universities": ['other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "general",
                        "name": "Accounting & Finance Core",
                        "term1_subjects": ["Financial Accounting - I", "Business Economics", "Commercial Communication", "Banking Principles"],
                        "term2_subjects": ["Financial Accounting - II", "Corporate Law & Ethics", "Business Statistics", "Direct Taxation"]
                    }
                ]
            },
            {
                "id": "bms",
                "name": "BMS (Bachelor of Management Studies)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "bms_en",
                        "name": "Management Studies Core (English Medium)",
                        "term1_subjects": ["Principles of Management", "Financial Accounting", "Business Law", "Business Statistics"],
                        "term2_subjects": ["Principles of Marketing", "Industrial Law", "Business Environment", "Managerial Economics"]
                    },
                    {
                        "id": "bms_gu",
                        "name": "મેનેજમેન્ટ સ્ટડીઝ (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["સંચાલનના સિદ્ધાંતો", "નાણાકીય હિસાબી પદ્ધતિ", "ધંધાકીય કાયદો", "ધંધાકીય આંકડાશાસ્ત્ર"],
                        "term2_subjects": ["બજાર સંચાલનના સિદ્ધાંતો", "ઔદ્યોગિક કાયદો", "ધંધાકીય વાતાવરણ", "સંચાલકીય અર્થશાસ્ત્ર"]
                    }
                ]
            }
        ]
    },
    {
        "id": "college_pg",
        "name": "College / University Postgraduate (PG)",
        "badge": "GTU MCA (Branch 94), GU MCA, M.Tech, MBA, M.Com, M.Sc, LLM",
        "scoring_system": "spi",
        "score_label": "SPI / SGPA (0 - 10)",
        "score_unit": "SPI",
        "max_score": 10.0,
        "courses": [
            # ======================== GTU MCA BRANCH 94 ========================
            {
                "id": "gtu_mca",
                "name": "MCA (Master of Computer Applications - GTU Scheme)",
                "universities": ['gtu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI (MC03094171 - Minor Project)",
                "streams": [
                    {
                        "id": "gtu_mca_en",
                        "name": "Master of Computer Applications (GTU Branch 94 - English Medium)",
                        "term1_subjects": [
                            "MC01094011 - Programming with C (5 Credits)",
                            "MC01094021 - Fundamental of Computer Organization (3 Credits)",
                            "MC01094031 - Relational Database Management Systems (4 Credits)",
                            "MC01094041 - Object Oriented Programming using JAVA (4 Credits)",
                            "MC01094051 - Web Technology Project (4 Credits)"
                        ],
                        "term2_subjects": [
                            "MC02094011 - Data Structure using C (4 Credits)",
                            "MC02094021 - Operating System (4 Credits)",
                            "MC02094031 - Computer Networking (4 Credits)",
                            "MC02094041 - Full Stack Development (4 Credits)",
                            "MC02094051 - Programming with Python (4 Credits)",
                            "MC02094061 - Indian Knowledge System (2 Credits)"
                        ]
                    },
                    {
                        "id": "gtu_mca_gu",
                        "name": "એમસીએ બ્રાન્ચ ૯૪ (ગુજરાતી માધ્યમ - GTU NEP માતૃભાષા પહેલ)",
                        "term1_subjects": [
                            "MC01094011 - સી પ્રોગ્રામિંગ (Programming with C - 5 Credits)",
                            "MC01094021 - કોમ્પ્યુટર ઓર્ગેનાઈઝેશનના પાયા (FCO - 3 Credits)",
                            "MC01094031 - રિલેશનલ ડેટાબેઝ મેનેજમેન્ટ સિસ્ટમ (RDBMS - 4 Credits)",
                            "MC01094041 - ઓબ્જેક્ટ ઓરિએન્ટેડ પ્રોગ્રામિંગ જાવા (Java OOP - 4 Credits)",
                            "MC01094051 - વેબ ટેકનોલોજી પ્રોજેક્ટ (Web Tech Project - 4 Credits)"
                        ],
                        "term2_subjects": [
                            "MC02094011 - સી દ્વારા ડેટા સ્ટ્રક્ચર (Data Structures using C - 4 Credits)",
                            "MC02094021 - ઓપરેટિંગ સિસ્ટમ (Operating Systems - 4 Credits)",
                            "MC02094031 - કોમ્પ્યુટર નેટવર્કિંગ (Computer Networking - 4 Credits)",
                            "MC02094041 - ફુલ સ્ટેક વેબ ડેવલપમેન્ટ (Full Stack Web Dev - 4 Credits)",
                            "MC02094051 - પાયથોન પ્રોગ્રામિંગ (Programming with Python - 4 Credits)",
                            "MC02094061 - ભારતીય જ્ઞાન પ્રણાલી (Indian Knowledge System - 2 Credits)"
                        ]
                    }
                ]
            },

            # ======================== GUJARAT UNIVERSITY MCA ========================
            {
                "id": "gu_mca",
                "name": "MCA (Master of Computer Applications - Gujarat University Scheme)",
                "universities": ['gu'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_mca_en",
                        "name": "Master of Computer Applications (English Medium - GU Scheme)",
                        "term1_subjects": [
                            "Advanced Data Structures using C++ (4 Credits)",
                            "Advanced Database Concepts RDBMS & NoSQL (4 Credits)",
                            "Computer Architecture and Operating Systems (4 Credits)",
                            "Mathematical Foundations of Computer Science (4 Credits)",
                            "Web Development Architecture HTML5 & PHP (4 Credits)"
                        ],
                        "term2_subjects": [
                            "Advanced Java Programming J2EE & Spring (4 Credits)",
                            "Design and Analysis of Algorithms DAA (4 Credits)",
                            "Information Security and Network Protocols (4 Credits)",
                            "Python for Data Science & Machine Learning (4 Credits)",
                            "Software Project Management & Agile (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_mca_gu",
                        "name": "એમસીએ અભ્યાસક્રમ (ગુજરાતી માધ્યમ - ગુજરાત યુનિવર્સિટી સ્કીમ)",
                        "term1_subjects": [
                            "સી++ દ્વારા ઉચ્ચ ડેટા સ્ટ્રક્ચર્સ (Advanced DSA - 4 Credits)",
                            "આધુનિક ડેટાબેઝ સિસ્ટમ્સ RDBMS અને NoSQL (4 Credits)",
                            "કોમ્પ્યુટર આર્કિટેક્ચર અને ઓપરેટિંગ સિસ્ટમ (4 Credits)",
                            "કોમ્પ્યુટર વિજ્ઞાનના ગાણિતિક પાયા (Math Foundations - 4 Credits)",
                            "વેબ ડેવલપમેન્ટ આર્કિટેક્ચર અને એન્જિનિયરિંગ (4 Credits)"
                        ],
                        "term2_subjects": [
                            "એડવાન્સ્ડ જાવા પ્રોગ્રામિંગ J2EE અને સ્પ્રિંગ (4 Credits)",
                            "અલ્ગોરિધમ્સની ડિઝાઇન અને વિશ્લેષણ DAA (4 Credits)",
                            "માહિતી સુરક્ષા અને નેટવર્ક પ્રોટોકોલ્સ (4 Credits)",
                            "ડેટા સાયન્સ અને મશીન લર્નિંગ માટે પાયથોન (4 Credits)",
                            "સોફ્ટવેર પ્રોજેક્ટ સંચાલન અને એજાઇલ (4 Credits)"
                        ]
                    }
                ]
            },

            # ======================== GUJARAT UNIVERSITY M.Sc IT/CS ========================
            {
                "id": "gu_msc_it_cs",
                "name": "M.Sc in Information Technology and Computer Science (Gujarat University)",
                "universities": ['gu'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_msc_it_cs_en",
                        "name": "M.Sc IT and CS (English Medium - GU)",
                        "term1_subjects": ["Advanced Algorithms", "Distributed Operating Systems", "Cloud Infrastructure", "Machine Learning Foundations"],
                        "term2_subjects": ["Deep Learning and NLP", "Big Data Technologies", "Cyber Security Protocols", "Research Methodology"]
                    },
                    {
                        "id": "gu_msc_it_cs_gu",
                        "name": "એમ.એસસી આઈટી અને કોમ્પ્યુટર સાયન્સ (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["એડવાન્સ્ડ અલ્ગોરિધમ્સ", "ડિસ્ટ્રિબ્યુટેડ ઓપરેટિંગ સિસ્ટમ્સ", "ક્લાઉડ ઇન્ફ્રાસ્ટ્રક્ચર", "મશીન લર્નિંગ ફાઉન્ડેશન"],
                        "term2_subjects": ["ડીપ લર્નિંગ અને એનએલપી (NLP)", "બિગ ડેટા ટેકનોલોજીઝ", "સાયબર સુરક્ષા પ્રોટોકોલ્સ", "સંશોધન પદ્ધતિ (Research Methodology)"]
                    }
                ]
            },
            # ======================== GUJARAT UNIVERSITY M.A. ========================
            {
                "id": "gu_ma",
                "name": "M.A. (Master of Arts - Gujarat University)",
                "universities": ["gu"],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_ma_psych_gu",
                        "name": "M.A. Psychology — મનોવિજ્ઞાન (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": [
                            "સંજ્ઞાનાત્મક પ્રક્રિયાઓ અને પ્રાયોગિક મનોવિજ્ઞાન (Cognitive Processes - 4 Credits)",
                            "મનોવૈજ્ઞાનિક સંશોધન પદ્ધતિ અને આંકડાશાસ્ત્ર (Research & Statistics - 4 Credits)",
                            "અદ્યતન મનોવૈજ્ઞાનિક કસોટીઓ અને પ્રાયોગિક મૂલ્યાંકન (Testing Practicals - 4 Credits)",
                            "વ્યક્તિત્વ સિદ્ધાંત અને મનોરોગશાસ્ત્ર (Psychopathology - 4 Credits)",
                            "પ્રાયોગિક મનોવિજ્ઞાન લેબ વર્ક (Experimental Lab Practicals - 4 Credits)"
                        ],
                        "term2_subjects": [
                            "નૈદાનિક મનોવિજ્ઞાન અને કાઉન્સેલિંગ કૌશલ્ય (Clinical Psychology - 4 Credits)",
                            "સામાજિક મનોવિજ્ઞાન અને માનવ સંબંધો (Social Psychology - 4 Credits)",
                            "સ્વાસ્થ્ય અને હકારાત્મક મનોવિજ્ઞાન (Health Psychology - 4 Credits)",
                            "મનોરોગ નિદાન અને સાયકોથેરાપી (Psychodiagnostics - 4 Credits)",
                            "મનોવૈજ્ઞાનિક ફિલ્ડ પ્રેક્ટિકમ અને પ્રોજેક્ટ વર્ક (Field Project / Thesis - 4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_psych_en",
                        "name": "M.A. Psychology (English Medium - GU)",
                        "term1_subjects": [
                            "Cognitive Processes & Experimental Psychology (4 Credits)",
                            "Research Methodology & Psychological Statistics (4 Credits)",
                            "Advanced Psychological Testing & Assessment (4 Credits)",
                            "Personality Theories & Psychopathology (4 Credits)",
                            "Experimental Psychology Laboratory Practicals (4 Credits)"
                        ],
                        "term2_subjects": [
                            "Clinical Psychology & Counseling Interventions (4 Credits)",
                            "Social Psychology & Group Dynamics (4 Credits)",
                            "Health & Neuropsychology (4 Credits)",
                            "Psychodiagnostics & Therapeutic Techniques (4 Credits)",
                            "Psychological Field Practicum & Master's Thesis (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_psych_hi",
                        "name": "एम.ए मनोविज्ञान — Psychology (हिन्दी माध्यम - GU)",
                        "term1_subjects": [
                            "संज्ञानात्मक प्रक्रियाएं एवं प्रायोगिक मनोविज्ञान (4 Credits)",
                            "मनोवैज्ञानिक अनुसंधान विधियां एवं सांख्यिकी (4 Credits)",
                            "उन्नत मनोवैज्ञानिक परीक्षण एवं मूल्यांकन (4 Credits)",
                            "व्यक्तित्व सिद्धांत एवं मनोविकृति विज्ञान (4 Credits)",
                            "प्रायोगिक मनोविज्ञान प्रयोगशाला कार्य (Lab Practicals - 4 Credits)"
                        ],
                        "term2_subjects": [
                            "नैदानिक मनोविज्ञान एवं परामर्श कौशल (4 Credits)",
                            "सामाजिक मनोविज्ञान एवं समूह गतिशीलता (4 Credits)",
                            "स्वास्थ्य एवं सकारात्मक मनोविज्ञान (4 Credits)",
                            "मनोवैज्ञानिक निदान एवं मनोचिकित्सा (4 Credits)",
                            "मनोवैज्ञानिक फील्ड प्रोजेक्ट एवं लघु शोध प्रबंध (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_en",
                        "name": "M.A. English Literature & Criticism (English Medium - GU)",
                        "term1_subjects": [
                            "English Literature & Criticism - I (4 Credits)",
                            "Research Methodology in Humanities (4 Credits)",
                            "Indian Writing in English (4 Credits)",
                            "Literary Theory & Cultural Studies (4 Credits)",
                            "Elective Seminar / Field Study (4 Credits)"
                        ],
                        "term2_subjects": [
                            "Modern World Literature (4 Credits)",
                            "American & Post-Colonial Literature (4 Credits)",
                            "Gender & Social Studies in Literature (4 Credits)",
                            "Translation & Applied Linguistics (4 Credits)",
                            "Major Term Project / Thesis Draft (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_gu",
                        "name": "એમ.એ ગુજરાતી ભાષા અને સાહિત્ય (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": [
                            "અર્વાચીન ગુજરાતી સાહિત્યનો ઇતિહાસ (4 Credits)",
                            "સાહિત્ય સિદ્ધાંત અને સંશોધન પદ્ધતિ (4 Credits)",
                            "મધ્યકાલીન ગુજરાતી પદ્ય સાહિત્ય (4 Credits)",
                            "ભાષા વિજ્ઞાન અને ગુજરાતી વ્યાકરણ (4 Credits)",
                            "વૈકલ્પિક અભ્યાસ અને સેમિનાર (4 Credits)"
                        ],
                        "term2_subjects": [
                            "ગુજરાતી સાહિત્ય વિવેચન (4 Credits)",
                            "ભારતીય અને પશ્ચિમી કાવ્યશાસ્ત્ર (4 Credits)",
                            "લોકસાહિત્ય અને ચારણી સાહિત્ય (4 Credits)",
                            "અનુવાદ વિજ્ઞાન અને પ્રત્યાયન (4 Credits)",
                            "મુખ્ય ટર્મ પ્રોજેક્ટ / નિબંધ (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_hi",
                        "name": "एम.ए हिन्दी साहित्य एवं भाषा विज्ञान (हिन्दी माध्यम - GU)",
                        "term1_subjects": [
                            "हिन्दी साहित्य का इतिहास (4 Credits)",
                            "मध्यकालीन काव्य एवं भक्ति साहित्य (4 Credits)",
                            "आधुनिक गद्य साहित्य (4 Credits)",
                            "भाषा विज्ञान एवं हिन्दी व्याकरण (4 Credits)",
                            "अनुसंधान प्रविधि एवं शोध संगोष्ठी (4 Credits)"
                        ],
                        "term2_subjects": [
                            "छायावादी एवं स्वातंत्र्योत्तर काव्य (4 Credits)",
                            "नाटक, रंगमंच एवं निबंध (4 Credits)",
                            "भारतीय एवं पाश्चात्य काव्यशास्त्र (4 Credits)",
                            "प्रयोजनमूलक हिन्दी एवं अनुवाद (4 Credits)",
                            "मुख्य टर्म शोध परियोजना / प्रोजेक्ट (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_soc",
                        "name": "M.A. Sociology — સમાજશાસ્ત્ર (Dual Medium - GU)",
                        "term1_subjects": [
                            "Theoretical Perspectives in Sociology (4 Credits)",
                            "Methodology of Social Research (4 Credits)",
                            "Sociology of Indian Society (4 Credits)",
                            "Rural & Urban Sociology (4 Credits)",
                            "Social Problems & Seminar (4 Credits)"
                        ],
                        "term2_subjects": [
                            "Contemporary Sociological Theories (4 Credits)",
                            "Sociology of Development & Social Change (4 Credits)",
                            "Gender & Society (4 Credits)",
                            "Social Statistics & Demography (4 Credits)",
                            "Sociological Fieldwork & Research Project (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_eco",
                        "name": "M.A. Economics — અર્થશાસ્ત્ર (Dual Medium - GU)",
                        "term1_subjects": [
                            "Advanced Microeconomic Analysis (4 Credits)",
                            "Macroeconomic Theory & Policy (4 Credits)",
                            "Quantitative Techniques & Econometrics (4 Credits)",
                            "Public Economics (4 Credits)",
                            "Economic Seminar (4 Credits)"
                        ],
                        "term2_subjects": [
                            "International Trade & Finance (4 Credits)",
                            "Economics of Growth & Development (4 Credits)",
                            "Indian Economic Policy & Issues (4 Credits)",
                            "Financial Institutions & Markets (4 Credits)",
                            "Economic Research Project / Term Paper (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_ma_his",
                        "name": "M.A. History — ઇતિહાસ (Dual Medium - GU)",
                        "term1_subjects": [
                            "Historiography & Historical Methodology (4 Credits)",
                            "Ancient Indian Society & Culture (4 Credits)",
                            "History of Gujarat (Up to 1960) (4 Credits)",
                            "World History (Modern World Trends) (4 Credits)",
                            "Historical Seminar (4 Credits)"
                        ],
                        "term2_subjects": [
                            "Medieval Indian Institutions & Culture (4 Credits)",
                            "Modern Indian Nationalist Movement (4 Credits)",
                            "Constitutional History of India (4 Credits)",
                            "Historical Archaeology & Epigraphy (4 Credits)",
                            "History Term Project / Field Report (4 Credits)"
                        ]
                    }
                ]
            },
            # ======================== GUJARAT UNIVERSITY MSW ========================
            {
                "id": "gu_msw",
                "name": "MSW (Master of Social Work - Gujarat University)",
                "universities": ["gu"],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SGPA",
                "streams": [
                    {
                        "id": "gu_msw_en",
                        "name": "Master of Social Work Core (English Medium - GU)",
                        "term1_subjects": [
                            "Social Work History, Philosophy & Ideologies (4 Credits)",
                            "Social Case Work & Working with Individuals (4 Credits)",
                            "Community Organization & Social Action (4 Credits)",
                            "Social Science Concepts for Social Work (4 Credits)",
                            "Concurrent Field Work Practicum - I (4 Credits)"
                        ],
                        "term2_subjects": [
                            "Social Group Work & Working with Groups (4 Credits)",
                            "Social Work Research & Statistics (4 Credits)",
                            "Social Welfare Administration & Policy (4 Credits)",
                            "Human Rights & Social Legislation (4 Credits)",
                            "Concurrent Field Work Practicum - II (4 Credits)"
                        ]
                    },
                    {
                        "id": "gu_msw_gu",
                        "name": "એમ.એસ.ડબલ્યુ સમાજ કાર્ય (ગુજરાતી માધ્યમ - ગુજરાત યુનિવર્સિટી)",
                        "term1_subjects": [
                            "સમાજ કાર્યનો ઇતિહાસ અને વિચારધારા (4 Credits)",
                            "સામાજિક કેસ વર્ક અને વ્યક્તિગત સહાય (4 Credits)",
                            "સમુદાય સંગઠન અને સામાજિક ક્રિયા (4 Credits)",
                            "સમાજ વિજ્ઞાનના મૂળભૂત ખ્યાલો (4 Credits)",
                            "પ્રાયોગિક ફિલ્ડ વર્ક પ્રેક્ટિકમ-૧ (4 Credits)"
                        ],
                        "term2_subjects": [
                            "સામાજિક જૂથ કાર્ય અને પદ્ધતિઓ (4 Credits)",
                            "સમાજ કાર્ય સંશોધન અને આંકડાશાસ્ત્ર (4 Credits)",
                            "સામાજિક કલ્યાણ વહીવટ અને નીતિઓ (4 Credits)",
                            "માનવ અધિકારો અને સામાજિક કાયદા (4 Credits)",
                            "પ્રાયોગિક ફિલ્ડ વર્ક પ્રેક્ટિકમ-૨ (4 Credits)"
                        ]
                    }
                ]
            },

            # ======================== SHARED MBA (GTU & GU) ========================
            {
                "id": "mba",
                "name": "MBA (Master of Business Administration - Finance, Marketing, HR, Analytics)",
                "universities": ['gtu', 'gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mba_en",
                        "name": "Management Studies Core (English Medium - અંગ્રેજી માધ્યમ)",
                        "term1_subjects": [
                            "Managerial Economics",
                            "Financial Accounting & Analysis",
                            "Marketing Strategy & Management",
                            "Human Resource & Organizational Behaviour"
                        ],
                        "term2_subjects": [
                            "Operations Research & Supply Chain",
                            "Strategic Management",
                            "Corporate Finance",
                            "Business Analytics & Decision Science"
                        ]
                    },
                    {
                        "id": "mba_gu",
                        "name": "એમબીએ સંચાલન અભ્યાસક્રમ (ગુજરાતી માધ્યમ - GTU & GU માન્ય)",
                        "term1_subjects": [
                            "સંચાલકીય અર્થશાસ્ત્ર (Managerial Economics)",
                            "નાણાકીય હિસાબી વિશ્લેષણ (Financial Accounting)",
                            "માર્કેટિંગ વ્યૂહરચના અને સંચાલન (Marketing Mgmt)",
                            "માનવ સંસાધન અને સંસ્થાકીય વર્તણૂક (HR & OB)"
                        ],
                        "term2_subjects": [
                            "ઓપરેશન્સ રિસર્ચ અને સપ્લાય ચેઈન (OR & SCM)",
                            "વ્યુહાત્મક સંચાલન (Strategic Management)",
                            "કોર્પોરેટ ફાઇનાન્સ (Corporate Finance)",
                            "વ્યાપારિક એનાલિટિક્સ અને નિર્ણય વિજ્ઞાન (Business Analytics)"
                        ]
                    }
                ]
            },

            # ======================== GUJARAT UNIVERSITY M.COM ========================
            {
                "id": "mcom",
                "name": "M.Com (Master of Commerce - Advanced Accounting & Finance)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mcom_en",
                        "name": "Advanced Commerce (English Medium - Gujarat University)",
                        "term1_subjects": ["Advanced Financial Management", "Strategic Management", "Accounting for Managerial Decisions", "Business Environment"],
                        "term2_subjects": ["Advanced Corporate Accounting", "International Business & Finance", "Research Methodology & Statistical Analysis", "Corporate Tax Planning"]
                    },
                    {
                        "id": "mcom_gu",
                        "name": "એમ.કોમ અદ્યતન વાણિજ્ય (ગુજરાતી માધ્યમ - ગુજરાત યુનિવર્સિટી)",
                        "term1_subjects": ["અદ્યતન નાણાકીય સંચાલન (Advanced Financial Mgmt)", "વ્યુહાત્મક સંચાલન (Strategic Mgmt)", "સંચાલકીય નિર્ણયો માટે હિસાબી પદ્ધતિ", "વ્યાપારી વાતાવરણ"],
                        "term2_subjects": ["અદ્યતન કોર્પોરેટ હિસાબી પદ્ધતિ (Corporate Accounts)", "આંતરરાષ્ટ્રીય વ્યાપાર અને નાણાં", "સંશોધન પદ્ધતિ અને આંકડાશાસ્ત્ર", "કોર્પોરેટ કર આયોજન (Corporate Tax Planning)"]
                    }
                ]
            },

            # ======================== GTU M.TECH DEGREES ========================
            {
                "id": "mtech_aiml",
                "name": "M.Tech in Artificial Intelligence & Data Science (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mtech_aiml_en",
                        "name": "Advanced AI & Machine Learning (English Medium)",
                        "term1_subjects": [
                            "Advanced Machine Learning",
                            "High Performance Computing for AI",
                            "Pattern Recognition & Computational Vision"
                        ],
                        "term2_subjects": [
                            "Deep Generative Models & LLMs",
                            "Advanced Natural Language Processing",
                            "Research Methodology & Technical Writing"
                        ]
                    },
                    {
                        "id": "mtech_aiml_gu",
                        "name": "અદ્યતન આર્ટિફિશિયલ ઇન્ટેલિજન્સ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": [
                            "એડવાન્સ્ડ મશીન લર્નિંગ",
                            "હાઈ પરફોર્મન્સ કમ્પ્યુટિંગ ફોર AI",
                            "પેટર્ન રેકગ્નિશન અને કોમ્પ્યુટેશનલ વિઝન"
                        ],
                        "term2_subjects": [
                            "ડીપ જનરેટિવ મોડેલ્સ અને એલએલએમ (LLMs)",
                            "એડવાન્સ્ડ નેચરલ લેંગ્વેજ પ્રોસેસિંગ (NLP)",
                            "સંશોધન પદ્ધતિ અને ટેકનિકલ લેખન"
                        ]
                    }
                ]
            },
            {
                "id": "mtech_cs",
                "name": "M.Tech in Computer Science & Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mtech_cs_en",
                        "name": "Advanced Computer Systems (English Medium)",
                        "term1_subjects": [
                            "Advanced Algorithms & Complexity",
                            "Advanced Computer Architecture",
                            "Information & Network Security"
                        ],
                        "term2_subjects": [
                            "Distributed & Cloud Systems",
                            "Big Data Frameworks & Systems",
                            "Research Methodology"
                        ]
                    },
                    {
                        "id": "mtech_cs_gu",
                        "name": "અદ્યતન કોમ્પ્યુટર સિસ્ટમ્સ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": [
                            "એડવાન્સ્ડ અલ્ગોરિધમ્સ અને જટિલતા",
                            "એડવાન્સ્ડ કોમ્પ્યુટર આર્કિટેક્ચર",
                            "માહિતી અને નેટવર્ક સુરક્ષા"
                        ],
                        "term2_subjects": [
                            "ડિસ્ટ્રિબ્યુટેડ અને ક્લાઉડ સિસ્ટમ્સ",
                            "બિગ ડેટા ફ્રેમવર્ક્સ અને સિસ્ટમ્સ",
                            "સંશોધન પદ્ધતિ (Research Methodology)"
                        ]
                    }
                ]
            },
            {
                "id": "mtech_mech",
                "name": "M.Tech in Mechanical Engineering (Thermal / CAD-CAM) (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mtech_mech_en",
                        "name": "Thermal & Manufacturing Systems (English Medium)",
                        "term1_subjects": [
                            "Advanced Thermodynamics & Combustion",
                            "Finite Element Analysis (FEA)",
                            "Advanced CAD / CAM"
                        ],
                        "term2_subjects": [
                            "Computational Fluid Dynamics (CFD)",
                            "Advanced Materials & Processing",
                            "Research Methodology"
                        ]
                    },
                    {
                        "id": "mtech_mech_gu",
                        "name": "થર્મલ અને મેન્યુફેક્ચરિંગ સિસ્ટમ્સ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": [
                            "એડવાન્સ્ડ થર્મોડાયનેમિક્સ અને કમ્બશન",
                            "ફાઇનાઇટ એલિમેન્ટ એનાલિસિસ (FEA)",
                            "એડવાન્સ્ડ CAD / CAM"
                        ],
                        "term2_subjects": [
                            "કોમ્પ્યુટેશનલ ફ્લુઇડ ડાયનેમિક્સ (CFD)",
                            "અદ્યતન સામગ્રી અને પ્રક્રિયા",
                            "સંશોધન પદ્ધતિ"
                        ]
                    }
                ]
            },
            {
                "id": "mtech_civil",
                "name": "M.Tech in Structural / Civil Engineering (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mtech_civil_en",
                        "name": "Structural Engineering (English Medium)",
                        "term1_subjects": ["Theory of Elasticity & Plasticity", "Advanced Structural Analysis", "Matrix Methods of Structural Analysis"],
                        "term2_subjects": ["Earthquake Resistant Design of Structures", "Design of Advanced Concrete Structures", "Finite Element Method in Civil Engineering"]
                    },
                    {
                        "id": "mtech_civil_gu",
                        "name": "સ્ટ્રક્ચરલ એન્જિનિયરિંગ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["સ્થિતિસ્થાપકતાનો સિદ્ધાંત (Elasticity)", "એડવાન્સ્ડ સ્ટ્રક્ચરલ એનાલિસિસ", "મેટ્રિક્સ પદ્ધતિઓ"],
                        "term2_subjects": ["ધરતીકંપ પ્રતિરોધક બાંધકામ ડિઝાઇન", "અદ્યતન કોંક્રિટ સ્ટ્રક્ચર્સ ડિઝાઇન", "સિવિલ એન્જિનિયરિંગમાં ફેમ (FEM)"]
                    }
                ]
            },
            {
                "id": "mtech_vlsi",
                "name": "M.Tech in VLSI Design & Embedded Systems (GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mtech_vlsi_en",
                        "name": "VLSI & Microelectronics (English Medium)",
                        "term1_subjects": ["Digital VLSI Design", "Analog IC Design", "Hardware Description Languages (Verilog/VHDL)"],
                        "term2_subjects": ["VLSI Testing & Verification", "Embedded RTOS & System Architecture", "Low Power VLSI Design"]
                    },
                    {
                        "id": "mtech_vlsi_gu",
                        "name": "વીએલએસઆઈ ડિઝાઇન અને એમ્બેડેડ સિસ્ટમ્સ (ગુજરાતી માધ્યમ - GTU NEP)",
                        "term1_subjects": ["ડિજિટલ વીએલએસઆઈ ડિઝાઇન", "એનાલોગ આઈસી ડિઝાઇન", "હાર્ડવેર વર્ણન ભાષાઓ (વેરિલોગ/VHDL)"],
                        "term2_subjects": ["વીએલએસઆઈ ટેસ્ટિંગ અને વેરિફિકેશન", "એમ્બેડેડ આરટીઓએસ (RTOS)", "લો પાવર વીએલએસઆઈ ડિઝાઇન"]
                    }
                ]
            },
            {
                "id": "msc_ds_ai",
                "name": "M.Sc in Data Science & Artificial Intelligence",
                "universities": ['gtu', 'gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "msc_ds_ai_en",
                        "name": "Data Science & Applied AI (English Medium)",
                        "term1_subjects": [
                            "Statistical Machine Learning",
                            "Big Data Engineering",
                            "Linear Algebra & Optimization"
                        ],
                        "term2_subjects": [
                            "Deep Learning Architectures",
                            "Time Series Analysis & Forecasting",
                            "Cloud Analytics Infrastructure"
                        ]
                    },
                    {
                        "id": "msc_ds_ai_gu",
                        "name": "ડેટા સાયન્સ અને એપ્લાઇડ AI (ગુજરાતી માધ્યમ)",
                        "term1_subjects": [
                            "આંકડાકીય મશીન લર્નિંગ",
                            "બિગ ડેટા એન્જિનિયરિંગ",
                            "લીનિયર અલ્જેબ્રા અને ઓપ્ટિમાઇઝેશન"
                        ],
                        "term2_subjects": [
                            "ડીપ લર્નિંગ આર્કિટેક્ચર્સ",
                            "ટાઇમ સિરીઝ એનાલિસિસ અને ફોરકાસ્ટિંગ",
                            "ક્લાઉડ એનાલિટિક્સ ઇન્ફ્રાસ્ટ્રક્ચર"
                        ]
                    }
                ]
            },
            {
                "id": "mpharm",
                "name": "M.Pharm (Master of Pharmacy - GTU)",
                "universities": ['gtu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "mpharm_en",
                        "name": "Pharmaceutics Specialization (English Medium)",
                        "term1_subjects": ["Modern Pharmaceutical Analytical Techniques", "Drug Delivery Systems", "Modern Pharmaceutics", "Regulatory Affairs"],
                        "term2_subjects": ["Molecular Pharmaceutics", "Advanced Biopharmaceutics & Pharmacokinetics", "Computer Aided Drug Delivery System", "Research Methodology"]
                    },
                    {
                        "id": "mpharm_gu",
                        "name": "ફાર્માસ્યુટિક્સ વિશેષતા (ગુજરાતી માધ્યમ - GTU)",
                        "term1_subjects": ["આધુનિક ફાર્માસ્યુટિકલ એનાલિટિકલ પદ્ધતિઓ", "ડ્રગ ડિલિવરી સિસ્ટમ્સ", "આધુનિક ફાર્માસ્યુટિક્સ", "રેગ્યુલેટરી અફેર્સ"],
                        "term2_subjects": ["મોલેક્યુલર ફાર્માસ્યુટિક્સ", "અદ્યતન બાયોફાર્માસ્યુટિક્સ અને ફાર્માકોકાઇનેટિક્સ", "કોમ્પ્યુટર એઇડેડ ડ્રગ ડિલિવરી", "સંશોધન પદ્ધતિ"]
                    }
                ]
            },
            {
                "id": "llm",
                "name": "LLM (Master of Laws - GU)",
                "universities": ['gu', 'other'],
                "terms": ["Semester 1", "Semester 2"],
                "target_term": "Semester 3 SPI",
                "streams": [
                    {
                        "id": "llm_en",
                        "name": "Corporate & Commercial Law (English Medium)",
                        "term1_subjects": ["Research Methods & Legal Writing", "Comparative Public Law", "Law and Justice in a Globalised World"],
                        "term2_subjects": ["Corporate Governance & Law", "Insolvency & Bankruptcy Code", "Commercial Arbitration & Dispute Resolution"]
                    },
                    {
                        "id": "llm_gu",
                        "name": "કોર્પોરેટ અને વ્યાપારી કાયદો (ગુજરાતી માધ્યમ - GU)",
                        "term1_subjects": ["સંશોધન પદ્ધતિઓ અને કાનૂની લેખન", "તુલનાત્મક જાહેર કાયદો", "વૈશ્વિકીકરણમાં કાયદો અને ન્યાય"],
                        "term2_subjects": ["કોર્પોરેટ ગવર્નન્સ અને કાયદો", "ઇન્સોલ્વન્સી એન્ડ બેન્કરપ્સી કોડ (IBC)", "વાણિજ્યિક આર્બિટ્રેશન અને વિવાદ નિવારણ"]
                    }
                ]
            }
        ]
    }
]


def get_school_subjects(standard, stream=None, medium="english", term=1):
    """Return only the catalog subjects for a school standard, medium and term."""
    try:
        standard = int(standard)
        level = next(item for item in EDUCATION_LEVELS if item["id"] == "school")
        course = next(item for item in level["courses"] if str(standard) in item["name"] or
                      (standard <= 8 and item["id"] == "class_junior"))
        streams = course.get("streams", [])
        wanted = (stream or "").lower()
        medium_token = "gu" if medium.lower().startswith("guj") else "en"
        selected = next((item for item in streams if wanted and wanted in item["id"]), None)
        selected = selected or next((item for item in streams if item["id"].endswith(medium_token)), None) or (streams[0] if streams else {})
        key = "term1_subjects" if str(term).lower() in ("1", "term1", "term_1") else "term2_subjects"
        return [{"code": str(i + 1), "name": name, "credits": None} for i, name in enumerate(selected.get(key, []))]
    except (StopIteration, TypeError, ValueError):
        return []


# Additional semester curricula for degrees whose old catalog only had two term lists.
# These are generated project curricula; institutions should replace them with their
# approved syllabus before treating them as official course catalogs.
_GENERATED_CURRICULA = {
    "computing": {
        3: ["Software Engineering", "Operating Systems", "Object-Oriented Analysis and Design", "Probability and Statistics", "Professional Communication"],
        4: ["Computer Networks", "Web Application Engineering", "Database Administration", "Java Enterprise Development", "Cyber Ethics"],
        5: ["Machine Learning", "Cloud Computing", "Mobile Application Engineering", "Information Security", "User Experience Design"],
        6: ["Big Data Analytics", "Distributed Systems", "DevOps and Containerization", "Advanced Database Systems", "Research Methods"],
        7: ["Artificial Intelligence", "Data Mining", "Software Quality and Testing", "IT Project Management", "Professional Elective"],
        8: ["Industry Internship", "Capstone Project", "Entrepreneurship and Innovation", "Technical Seminar", "Professional Ethics"],
    },
    "mechanical": {
        3: ["Thermodynamics", "Strength of Materials", "Manufacturing Processes", "Engineering Materials", "Mechanical Drawing"],
        4: ["Fluid Mechanics", "Machine Design", "Theory of Machines", "Metrology and Instrumentation", "Workshop Practice"],
        5: ["Heat Transfer", "Refrigeration and Air Conditioning", "CNC and Automation", "Finite Element Methods", "Industrial Engineering"],
        6: ["Internal Combustion Engines", "CAD and Product Design", "Production Planning", "Tribology", "Control Systems"],
        7: ["Robotics in Manufacturing", "Renewable Energy Systems", "Quality Engineering", "Operations Research", "Technical Elective"],
        8: ["Automotive Systems", "Advanced Manufacturing", "Industry Internship", "Capstone Design Project", "Professional Ethics"],
    },
    "civil": {
        3: ["Surveying and Geomatics", "Building Materials", "Structural Analysis", "Fluid Mechanics", "Construction Drawing"],
        4: ["Reinforced Concrete Design", "Geotechnical Engineering", "Transportation Engineering", "Hydrology", "Quantity Surveying"],
        5: ["Steel Structure Design", "Foundation Engineering", "Highway Engineering", "Environmental Engineering", "Construction Planning"],
        6: ["Earthquake Resistant Design", "Irrigation Engineering", "Urban Infrastructure", "Building Services", "Project Estimation"],
        7: ["Bridge Engineering", "GIS for Civil Infrastructure", "Sustainable Construction", "Contracts and Project Management", "Technical Elective"],
        8: ["Advanced Structural Design", "Smart Cities and Infrastructure", "Industry Internship", "Capstone Design Project", "Professional Ethics"],
    },
    "electrical": {
        3: ["Electrical Machines", "Analog Electronics", "Network Theory", "Electromagnetic Fields", "Electrical Measurements"],
        4: ["Power Systems", "Control Engineering", "Digital Electronics", "Microprocessors", "Electrical Materials"],
        5: ["Power Electronics", "Electrical Drives", "Signals and Systems", "Protection Systems", "Embedded Controllers"],
        6: ["High Voltage Engineering", "Renewable Power Systems", "Industrial Automation", "Power System Analysis", "Instrumentation"],
        7: ["Smart Grid Technology", "Electric Vehicle Systems", "Energy Management", "PLC and SCADA", "Technical Elective"],
        8: ["Advanced Power System Design", "Electrical Safety and Standards", "Industry Internship", "Capstone Design Project", "Professional Ethics"],
    },
    "business": {
        3: ["Business Research Methods", "Cost and Management Accounting", "Human Resource Management", "Business Statistics", "Business Law"],
        4: ["Corporate Finance", "Marketing Strategy", "Operations Management", "Organizational Behaviour", "Business Analytics"],
        5: ["Investment Analysis", "Consumer Behaviour", "Supply Chain Management", "Taxation Practice", "Entrepreneurship"],
        6: ["Strategic Management", "International Business", "Digital Marketing", "Banking and Insurance", "Business Communication"],
        7: ["Corporate Governance", "Financial Markets", "Project Management", "Applied Business Analytics", "Specialization Elective"],
        8: ["Industry Internship", "Business Consulting Project", "Innovation Management", "Research Dissertation", "Professional Ethics"],
    },
    "law": {
        3: ["Constitutional Law", "Law of Contracts", "Law of Crimes", "Legal Methods", "Family Law"],
        4: ["Administrative Law", "Property Law", "Civil Procedure", "Corporate Law", "Evidence Law"],
        5: ["Labour Law", "Tax Law", "Intellectual Property Law", "Alternative Dispute Resolution", "Legal Drafting"],
        6: ["Environmental Law", "International Law", "Human Rights Law", "Criminal Procedure", "Moot Court Practice"],
        7: ["Competition Law", "Technology and Data Law", "Insolvency Law", "Trial Advocacy", "Legal Aid Clinic"],
        8: ["Commercial Arbitration", "Comparative Law", "Judicial Process", "Legal Internship", "Research Dissertation"],
    },
    "science": {
        3: ["Classical Mechanics", "Organic Chemistry", "Linear Algebra", "Scientific Computing", "Laboratory Methods"],
        4: ["Electromagnetism", "Physical Chemistry", "Differential Equations", "Modern Physics", "Analytical Chemistry"],
        5: ["Quantum Physics", "Inorganic Chemistry", "Numerical Methods", "Spectroscopy", "Scientific Instrumentation"],
        6: ["Statistical Mechanics", "Biochemistry", "Mathematical Modelling", "Materials Science", "Research Methods"],
        7: ["Computational Physics", "Environmental Chemistry", "Applied Statistics", "Nanoscience", "Science Communication"],
        8: ["Advanced Experimental Methods", "Interdisciplinary Science", "Research Internship", "Final Year Project", "Scientific Ethics"],
    },
    "health": {
        3: ["Human Anatomy", "Physiology", "Pathology", "Clinical Biochemistry", "Patient Communication"],
        4: ["Pharmacology", "Microbiology", "Diagnostic Methods", "Public Health", "Clinical Practice I"],
        5: ["Medical Imaging", "Therapeutic Practice", "Epidemiology", "Healthcare Informatics", "Clinical Practice II"],
        6: ["Advanced Diagnostics", "Rehabilitation Methods", "Health Administration", "Research in Health Sciences", "Clinical Practice III"],
        7: ["Community Health", "Specialty Care", "Patient Safety", "Evidence-Based Practice", "Clinical Internship"],
        8: ["Advanced Clinical Practice", "Healthcare Quality Systems", "Professional Internship", "Final Year Project", "Professional Ethics"],
    },
    "design_media": {
        3: ["Visual Communication", "Design Research", "Digital Illustration", "Typography Systems", "Creative Writing"],
        4: ["Interaction Design", "Photography and Imaging", "Media Production", "Brand Strategy", "Communication Theory"],
        5: ["Motion Graphics", "User Research", "Editorial Design", "Broadcast Production", "Media Law"],
        6: ["Service Design", "Documentary Practice", "Campaign Planning", "Digital Publishing", "Audience Analytics"],
        7: ["Design Entrepreneurship", "Advanced Media Practice", "Portfolio Studio", "Internship Preparation", "Specialization Elective"],
        8: ["Industry Internship", "Graduation Portfolio", "Major Project", "Professional Seminar", "Media Ethics"],
    },
    "generic": {
        3: ["Discipline Research Methods", "Applied Theory I", "Quantitative Methods", "Professional Communication", "Field Practice I"],
        4: ["Applied Theory II", "Systems and Institutions", "Data and Evidence", "Professional Practice I", "Critical Analysis"],
        5: ["Advanced Methods I", "Specialist Practice I", "Policy and Society", "Project Planning", "Field Practice II"],
        6: ["Advanced Methods II", "Specialist Practice II", "Program Evaluation", "Professional Practice II", "Research Seminar"],
        7: ["Contemporary Issues", "Leadership and Management", "Applied Research", "Internship Preparation", "Specialization Elective"],
        8: ["Industry or Field Internship", "Major Project", "Research Dissertation", "Professional Seminar", "Ethics and Standards"],
    },
}


def _curriculum_group(course_id, course_name):
    key = f"{course_id} {course_name}".lower()
    if any(term in key for term in ("law", "llb", "llm")): return "law"
    if any(term in key for term in ("nursing", "medical", "physiotherapy", "bmlt", "pharm")): return "health"
    if any(term in key for term in ("mechanical", "automobile", "aerospace", "robotics")): return "mechanical"
    if "civil" in key or "architecture" in key: return "civil"
    if any(term in key for term in ("electrical", "electronics", "vlsi")): return "electrical"
    if any(term in key for term in ("chemical", "biotech")): return "science"
    if any(term in key for term in ("commerce", "business", "management", "mba", "bba", "bms")): return "business"
    if any(term in key for term in ("science", "physics", "chemistry", "agriculture")): return "science"
    if any(term in key for term in ("journalism", "media", "design", "hospitality")): return "design_media"
    if any(term in key for term in ("computer", "information technology", "mca", "bca", "data science", "cyber", "artificial intelligence", "aiml", "software")): return "computing"
    return "generic"


def get_course_semester_count(course_id, education_level=None):
    """Return the supported semester count for a catalog course."""
    try:
        for level in EDUCATION_LEVELS:
            if education_level and level["id"] != education_level:
                continue
            course = next((c for c in level.get("courses", []) if c["id"] == course_id), None)
            if not course:
                continue
            if level["id"] == "school":
                return 2
            if level["id"] == "college_pg":
                return 4
            title = course["name"].lower()
            return 8 if any(word in title for word in ("engineering", "b.tech", "b.e.", "diploma", "b.arch", "b.pharm", "bpt", "nursing", "medicine")) else 6
    except (KeyError, TypeError):
        pass
    return 8 if education_level == "college_ug" else 4


def get_college_subjects(course_id, semester, medium="english", stream_id=None):
    """Generate a distinct, structured subject list for each supported semester."""
    try:
        semester = int(semester)
        level = next(item for item in EDUCATION_LEVELS if item["id"] != "school" and
                     any(c["id"] == course_id for c in item.get("courses", [])))
        course = next(c for c in level["courses"] if c["id"] == course_id)
        if semester < 1 or semester > get_course_semester_count(course_id, level["id"]):
            return []
        medium_token = "gu" if medium.lower().startswith("guj") else "en"
        streams = course.get("streams", [])
        stream = next((s for s in streams if stream_id and s["id"] == stream_id), None)
        stream = stream or next((s for s in streams if s["id"].endswith(medium_token)), streams[0] if streams else {})
        if semester <= 2:
            term_key = "term1_subjects" if semester == 1 else "term2_subjects"
            names = stream.get(term_key, [])
        else:
            group = _curriculum_group(course_id, course["name"])
            names = _GENERATED_CURRICULA[group].get(semester, _GENERATED_CURRICULA["generic"][semester])
        group = _curriculum_group(course_id, course["name"])
        previous_names = set()
        for prior_semester in range(1, semester):
            if prior_semester <= 2:
                prior_key = "term1_subjects" if prior_semester == 1 else "term2_subjects"
                prior_items = stream.get(prior_key, [])
            else:
                prior_items = _GENERATED_CURRICULA[group].get(prior_semester, _GENERATED_CURRICULA["generic"][prior_semester])
            for prior_item in prior_items:
                clean = re.sub(r"\(\d+\s*Credits?\)", "", str(prior_item), flags=re.I).strip()
                clean = re.sub(r"^[A-Z]{1,8}\d{4,}\s*[-–:]\s*", "", clean).strip()
                previous_names.add(clean.casefold())
        parsed = []
        for index, raw in enumerate(names):
            text = str(raw).strip()
            credit_match = re.search(r"\((\d+)\s*Credits?\)", text, re.I)
            credits = int(credit_match.group(1)) if credit_match else 4
            if credit_match:
                text = text[:credit_match.start()].strip()
            code_match = re.match(r"^([A-Z]{1,8}\d{4,})\s*[-–:]\s*(.*)$", text)
            code = code_match.group(1) if code_match else f"{course_id.upper()}-S{semester}-{index + 1:02d}"
            name = code_match.group(2).strip() if code_match else text
            if name.casefold() in previous_names:
                candidate = f"Applied {name}"
                while candidate.casefold() in previous_names:
                    candidate += " II"
                name = candidate
            previous_names.add(name.casefold())
            if semester > 2:
                credits = 5 if any(word in name.lower() for word in ("project", "internship", "laboratory", "lab")) else (3 if "elective" in name.lower() else 4)
            parsed.append({"code": code, "name": name, "credits": credits})
        return parsed
    except (StopIteration, TypeError, ValueError):
        return []

# Behavioral and study habit parameter options
STUDY_HOURS_OPTIONS = [
    {"value": 1, "label": "Less than 1 hour / day (Minimal)"},
    {"value": 2, "label": "1 - 2 hours / day (Moderate)"},
    {"value": 3, "label": "2 - 3 hours / day (Consistent)"},
    {"value": 4, "label": "3 - 5 hours / day (Dedicated)"},
    {"value": 5, "label": "More than 5 hours / day (Intensive)"},
]

ASSIGNMENT_COMPLETION_OPTIONS = [
    {"value": 1, "label": "Rarely / Under 50% completed"},
    {"value": 2, "label": "50% - 75% completed"},
    {"value": 3, "label": "75% - 90% completed on time"},
    {"value": 4, "label": "90% - 100% consistently submitted on time"},
]

EXAM_PREPARATION_OPTIONS = [
    {"value": 1, "label": "Last minute / Night before exam"},
    {"value": 2, "label": "1 - 2 weeks before exams"},
    {"value": 3, "label": "3 - 4 weeks in advance"},
    {"value": 4, "label": "Continuous throughout the semester / term"},
]

TIME_MANAGEMENT_OPTIONS = [
    {"value": 1, "label": "Poor (Frequent procrastination & cramming)"},
    {"value": 2, "label": "Fair (Struggles with deadlines occasionally)"},
    {"value": 3, "label": "Good (Structured study schedule maintained)"},
    {"value": 4, "label": "Excellent (Proactive planning & revision)"},
]

LEARNING_RESOURCE_OPTIONS = [
    {"value": 1, "label": "Class notes only"},
    {"value": 2, "label": "Class notes + Reference textbooks"},
    {"value": 3, "label": "Textbooks + Online lectures / YouTube / tutorials"},
    {"value": 4, "label": "Comprehensive (Textbooks, video lectures, practice tests, coding/engineering labs)"},
]

ACADEMIC_GOAL_OPTIONS = [
    {"value": "distinction", "label": "Top Rank / Distinction (>= 8.5 SPI or >= 85%)"},
    {"value": "first_class", "label": "First Class with Distinction (7.0 - 8.4 SPI or 70-84%)"},
    {"value": "average", "label": "Consistent Passing & Clearing Backlogs (5.5 - 6.9 SPI or 55-69%)"},
    {"value": "improve", "label": "Significant Recovery / Grade Improvement"},
]

UNIVERSITIES = [
    {
        "id": "gtu",
        "name": "Gujarat Technological University (GTU)",
        "short_name": "GTU",
        "badge": "GTU 10-Point Scale (AA, AB, BB, BC, CC, CD, DD, FF)",
        "grading_system": "gtu",
        "score_label": "GTU SPI / CPI (0 - 10)",
        "score_unit": "SPI"
    },
    {
        "id": "gu",
        "name": "Gujarat University (GU)",
        "short_name": "GU",
        "badge": "GU CBCS 10-Point Scale (O+, O, A+, A, B+, B, C, P, F)",
        "grading_system": "gu",
        "score_label": "GU SGPA / CGPA (0 - 10)",
        "score_unit": "SGPA"
    },
    {
        "id": "other",
        "name": "Other University / Autonomous Institute",
        "short_name": "Other University",
        "badge": "UGC 10-Point / Percentage System",
        "grading_system": "other",
        "score_label": "Score / GPA (0 - 10)",
        "score_unit": "SPI/GPA"
    }
]
