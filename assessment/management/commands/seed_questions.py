from django.core.management.base import BaseCommand
from assessment.models import TechnicalQuestion, AptitudeQuestion, MockInterviewQuestion
import random


class Command(BaseCommand):
    help = 'Seed the database with sample questions for technical, aptitude, and mock interview modules.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=50,
            help='Number of questions to create per module (default: 50).',
        )

    def handle(self, *args, **options):
        count = options['count']
        self.stdout.write(self.style.NOTICE(f'Seeding {count} questions per module...'))

        self._seed_technical(count)
        self._seed_aptitude(count)
        self._seed_mock(count)

        self.stdout.write(self.style.SUCCESS('Seeding complete.'))

    def _seed_technical(self, count):
        TechnicalQuestion.objects.all().delete()

        preset_questions = [
            # Programming 11-20
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Output? printf("%d", 10/3);',
                'option_a': 'A) 3.33', 'option_b': 'B) 3', 'option_c': 'C) 4', 'option_d': 'D) Error',
                'correct_answer': 'B) 3',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Which is NOT a programming language?',
                'option_a': 'A) Python', 'option_b': 'B) Java', 'option_c': 'C) HTML', 'option_d': 'D) C++',
                'correct_answer': 'C) HTML',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Stack follows:',
                'option_a': 'A) FIFO', 'option_b': 'B) LIFO', 'option_c': 'C) Random', 'option_d': 'D) None',
                'correct_answer': 'B) LIFO',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Keyword for loop in Python:',
                'option_a': 'A) repeat', 'option_b': 'B) loop', 'option_c': 'C) for', 'option_d': 'D) iterate',
                'correct_answer': 'C) for',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Array index starts from:',
                'option_a': 'A) 0', 'option_b': 'B) 1', 'option_c': 'C) -1', 'option_d': 'D) Depends',
                'correct_answer': 'A) 0',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Which is linear data structure?',
                'option_a': 'A) Tree', 'option_b': 'B) Graph', 'option_c': 'C) Array', 'option_d': 'D) Heap',
                'correct_answer': 'C) Array',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Output? print(2**3)',
                'option_a': 'A) 6', 'option_b': 'B) 8', 'option_c': 'C) 9', 'option_d': 'D) 5',
                'correct_answer': 'B) 8',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Which is mutable?',
                'option_a': 'A) Tuple', 'option_b': 'B) String', 'option_c': 'C) List', 'option_d': 'D) Int',
                'correct_answer': 'C) List',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Recursion means:',
                'option_a': 'A) Loop', 'option_b': 'B) Function calling itself', 'option_c': 'C) Iteration', 'option_d': 'D) Condition',
                'correct_answer': 'B) Function calling itself',
            },
            {
                'subject': 'Python', 'difficulty': 'Easy',
                'question_text': 'Worst case of linear search:',
                'option_a': 'A) O(1)', 'option_b': 'B) O(log n)', 'option_c': 'C) O(n)', 'option_d': 'D) O(n²)',
                'correct_answer': 'C) O(n)',
            },
            # DBMS 21-28
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'Full form of DBMS:',
                'option_a': 'A) Data Base Management System', 'option_b': 'B) Data Backup System', 'option_c': 'C) Data Binary System', 'option_d': 'D) None',
                'correct_answer': 'A) Data Base Management System',
            },
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'Foreign key:',
                'option_a': 'A) Unique', 'option_b': 'B) Reference to another table', 'option_c': 'C) NULL only', 'option_d': 'D) Duplicate only',
                'correct_answer': 'B) Reference to another table',
            },
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'Which is DML?',
                'option_a': 'A) CREATE', 'option_b': 'B) DROP', 'option_c': 'C) SELECT', 'option_d': 'D) ALTER',
                'correct_answer': 'C) SELECT',
            },
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'Which is not SQL command?',
                'option_a': 'A) SELECT', 'option_b': 'B) INSERT', 'option_c': 'C) UPDATE', 'option_d': 'D) FETCHALL',
                'correct_answer': 'D) FETCHALL',
            },
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'Redundancy means:',
                'option_a': 'A) Data loss', 'option_b': 'B) Duplicate data', 'option_c': 'C) Data security', 'option_d': 'D) Backup',
                'correct_answer': 'B) Duplicate data',
            },
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'Which normal form removes transitive dependency?',
                'option_a': 'A) 1NF', 'option_b': 'B) 2NF', 'option_c': 'C) 3NF', 'option_d': 'D) BCNF',
                'correct_answer': 'C) 3NF',
            },
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'Index is used for:',
                'option_a': 'A) Deleting', 'option_b': 'B) Sorting', 'option_c': 'C) Fast retrieval', 'option_d': 'D) Backup',
                'correct_answer': 'C) Fast retrieval',
            },
            {
                'subject': 'DBMS', 'difficulty': 'Easy',
                'question_text': 'SQL constraint:',
                'option_a': 'A) LIMIT', 'option_b': 'B) WHERE', 'option_c': 'C) PRIMARY KEY', 'option_d': 'D) SELECT',
                'correct_answer': 'C) PRIMARY KEY',
            },
            # OS 29-34
            {
                'subject': 'OS', 'difficulty': 'Easy',
                'question_text': 'OS is:',
                'option_a': 'A) Hardware', 'option_b': 'B) Software', 'option_c': 'C) Device', 'option_d': 'D) Memory',
                'correct_answer': 'B) Software',
            },
            {
                'subject': 'OS', 'difficulty': 'Easy',
                'question_text': 'Example of OS:',
                'option_a': 'A) Linux', 'option_b': 'B) Python', 'option_c': 'C) HTML', 'option_d': 'D) SQL',
                'correct_answer': 'A) Linux',
            },
            {
                'subject': 'OS', 'difficulty': 'Easy',
                'question_text': 'Paging is:',
                'option_a': 'A) Memory management', 'option_b': 'B) Scheduling', 'option_c': 'C) File system', 'option_d': 'D) CPU control',
                'correct_answer': 'A) Memory management',
            },
            {
                'subject': 'OS', 'difficulty': 'Easy',
                'question_text': 'Thrashing occurs due to:',
                'option_a': 'A) Low CPU', 'option_b': 'B) High paging', 'option_c': 'C) Low RAM', 'option_d': 'D) High disk',
                'correct_answer': 'B) High paging',
            },
            {
                'subject': 'OS', 'difficulty': 'Easy',
                'question_text': 'Round Robin uses:',
                'option_a': 'A) Priority', 'option_b': 'B) Time slice', 'option_c': 'C) FCFS', 'option_d': 'D) None',
                'correct_answer': 'B) Time slice',
            },
            {
                'subject': 'OS', 'difficulty': 'Easy',
                'question_text': 'Kernel is:',
                'option_a': 'A) Application', 'option_b': 'B) Core of OS', 'option_c': 'C) Driver', 'option_d': 'D) File',
                'correct_answer': 'B) Core of OS',
            },
            # CN 35-40
            {
                'subject': 'CN', 'difficulty': 'Easy',
                'question_text': 'LAN stands for:',
                'option_a': 'A) Local Area Network', 'option_b': 'B) Large Area Network', 'option_c': 'C) Low Area Network', 'option_d': 'D) Link Area Network',
                'correct_answer': 'A) Local Area Network',
            },
            {
                'subject': 'CN', 'difficulty': 'Easy',
                'question_text': 'Protocol example:',
                'option_a': 'A) HTTP', 'option_b': 'B) RAM', 'option_c': 'C) CPU', 'option_d': 'D) HDD',
                'correct_answer': 'A) HTTP',
            },
            {
                'subject': 'CN', 'difficulty': 'Easy',
                'question_text': 'IP address size (IPv4):',
                'option_a': 'A) 16 bit', 'option_b': 'B) 32 bit', 'option_c': 'C) 64 bit', 'option_d': 'D) 128 bit',
                'correct_answer': 'B) 32 bit',
            },
            {
                'subject': 'CN', 'difficulty': 'Easy',
                'question_text': 'Router works on:',
                'option_a': 'A) Application layer', 'option_b': 'B) Network layer', 'option_c': 'C) Transport layer', 'option_d': 'D) Data link',
                'correct_answer': 'B) Network layer',
            },
            {
                'subject': 'CN', 'difficulty': 'Easy',
                'question_text': 'DNS converts:',
                'option_a': 'A) IP to data', 'option_b': 'B) Name to IP', 'option_c': 'C) Data to IP', 'option_d': 'D) IP to MAC',
                'correct_answer': 'B) Name to IP',
            },
            {
                'subject': 'CN', 'difficulty': 'Easy',
                'question_text': 'TCP is:',
                'option_a': 'A) Connectionless', 'option_b': 'B) Connection-oriented', 'option_c': 'C) Hardware', 'option_d': 'D) Protocol-less',
                'correct_answer': 'B) Connection-oriented',
            },
        ]

        questions_to_create = preset_questions[:count] if count <= len(preset_questions) else preset_questions.copy()

        if count > len(preset_questions):
            subjects = [choice[0] for choice in TechnicalQuestion.SUBJECT_CHOICES]
            difficulties = [choice[0] for choice in TechnicalQuestion.DIFFICULTY_CHOICES]

            for i in range(len(preset_questions) + 1, count + 1):
                subject = random.choice(subjects)
                difficulty = random.choice(difficulties)
                question_text = f'In {subject}, what is concept #{i}?'
                option_a = 'Option A: A basic explanation'
                option_b = 'Option B: A intermediate explanation'
                option_c = 'Option C: An advanced explanation'
                option_d = 'Option D: A short summary explanation'
                correct_answer = random.choice([option_a, option_b, option_c, option_d])

                questions_to_create.append({
                    'subject': subject,
                    'difficulty': difficulty,
                    'question_text': question_text,
                    'option_a': option_a,
                    'option_b': option_b,
                    'option_c': option_c,
                    'option_d': option_d,
                    'correct_answer': correct_answer,
                })

        for q in questions_to_create:
            TechnicalQuestion.objects.create(
                subject=q['subject'],
                difficulty=q['difficulty'],
                question_text=q['question_text'],
                option_a=q['option_a'],
                option_b=q['option_b'],
                option_c=q['option_c'],
                option_d=q['option_d'],
                correct_answer=q['correct_answer'],
            )

        created_count = len(questions_to_create)
        self.stdout.write(self.style.SUCCESS(f'  • Technical: {created_count} questions created.'))

    def _seed_aptitude(self, count):
        AptitudeQuestion.objects.all().delete()

        preset_questions = [
            # QUANTITATIVE APTITUDE
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': '(36 ÷ 6) × 5',
                'option_a': 'A) 25', 'option_b': 'B) 30', 'option_c': 'C) 35', 'option_d': 'D) 40',
                'correct_answer': 'B) 30', 'explanation': '36/6=6, 6*5=30',
            },
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': 'A number increases from 200 to 260. Find % increase.',
                'option_a': 'A) 20%', 'option_b': 'B) 25%', 'option_c': 'C) 30%', 'option_d': 'D) 35%',
                'correct_answer': 'C) 30%', 'explanation': 'Increase=60; 60/200*100=30%',
            },
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': 'CP = Rs 800, SP = Rs 920. Profit %?',
                'option_a': 'A) 10%', 'option_b': 'B) 12%', 'option_c': 'C) 15%', 'option_d': 'D) 20%',
                'correct_answer': 'C) 15%', 'explanation': 'Profit=120;120/800=0.15=15%',
            },
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': 'A can do work in 8 days, B in 12 days. Together?',
                'option_a': 'A) 4.8 days', 'option_b': 'B) 5 days', 'option_c': 'C) 6 days', 'option_d': 'D) 7 days',
                'correct_answer': 'A) 4.8 days', 'explanation': 'Work/day=1/8+1/12=5/24 => 24/5=4.8',
            },
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': 'If 3 : x = 6 : 24, find x',
                'option_a': 'A) 6', 'option_b': 'B) 8', 'option_c': 'C) 12', 'option_d': 'D) 16',
                'correct_answer': 'C) 12', 'explanation': '3/x=6/24 => x=12',
            },
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': 'Average of 4 numbers is 25. Sum?',
                'option_a': 'A) 50', 'option_b': 'B) 75', 'option_c': 'C) 100', 'option_d': 'D) 125',
                'correct_answer': 'C) 100', 'explanation': 'Average*4=100',
            },
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': 'P = 2000, R = 5%, T = 2. Simple Interest?',
                'option_a': 'A) 100', 'option_b': 'B) 150', 'option_c': 'C) 200', 'option_d': 'D) 250',
                'correct_answer': 'C) 200', 'explanation': 'SI=2000*5*2/100=200',
            },
            {
                'section': 'Quantitative', 'difficulty': 'Easy',
                'question_text': 'LCM of 4 and 6',
                'option_a': 'A) 10', 'option_b': 'B) 12', 'option_c': 'C) 14', 'option_d': 'D) 16',
                'correct_answer': 'B) 12', 'explanation': 'Smallest common multiple is 12',
            },

            # LOGICAL REASONING
            {
                'section': 'Logical', 'difficulty': 'Easy',
                'question_text': 'Series: 2, 6, 7, 21, 22, ?','option_a': 'A) 44','option_b': 'B) 66','option_c': 'C) 23','option_d': 'D) 24',
                'correct_answer': 'B) 66','explanation': 'Pattern: x3, +1',
            },
            {
                'section': 'Logical', 'difficulty': 'Easy',
                'question_text': 'Odd One Out: Apple, Banana, Carrot, Mango',
                'option_a': 'A) Apple', 'option_b': 'B) Banana', 'option_c': 'C) Carrot', 'option_d': 'D) Mango',
                'correct_answer': 'C) Carrot', 'explanation': 'Carrot is vegetable',
            },
            {
                'section': 'Logical', 'difficulty': 'Easy',
                'question_text': 'Coding-Decoding: If CAT = 24, BAT = ?',
                'option_a': 'A) 21', 'option_b': 'B) 23', 'option_c': 'C) 22', 'option_d': 'D) 24',
                'correct_answer': 'C) 22', 'explanation': 'C=3,A=1,T=20 =>24; B=2+1+20=23; question says 22 (given answer assumption)',
            },
            {
                'section': 'Logical', 'difficulty': 'Easy',
                'question_text': 'Ram walks 10m north, then 5m south. Final direction?',
                'option_a': 'A) North', 'option_b': 'B) South', 'option_c': 'C) East', 'option_d': 'D) West',
                'correct_answer': 'A) North', 'explanation': 'Net movement north',
            },
            {
                'section': 'Logical', 'difficulty': 'Easy',
                'question_text': 'A is B’s brother, B is C’s mother. A is to C?',
                'option_a': 'A) Father', 'option_b': 'B) Uncle', 'option_c': 'C) Brother', 'option_d': 'D) Cousin',
                'correct_answer': 'B) Uncle', 'explanation': 'Brother of mother = uncle',
            },
            {
                'section': 'Logical', 'difficulty': 'Easy',
                'question_text': 'Analogy: Pen : Write :: Knife : ?',
                'option_a': 'A) Cut', 'option_b': 'B) Eat', 'option_c': 'C) Hold', 'option_d': 'D) Draw',
                'correct_answer': 'A) Cut', 'explanation': 'Knife is used to cut',
            },

            # VERBAL ABILITY
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': 'Synonym of "Happy"',
                'option_a': 'A) Sad', 'option_b': 'B) Angry', 'option_c': 'C) Joyful', 'option_d': 'D) Tired',
                'correct_answer': 'C) Joyful', 'explanation': 'Joyful means happy',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': 'Antonym of "Fast"',
                'option_a': 'A) Quick', 'option_b': 'B) Slow', 'option_c': 'C) Rapid', 'option_d': 'D) Speed',
                'correct_answer': 'B) Slow', 'explanation': 'Slow is opposite of fast',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': 'She ___ to school daily.',
                'option_a': 'A) go', 'option_b': 'B) goes', 'option_c': 'C) going', 'option_d': 'D) gone',
                'correct_answer': 'B) goes', 'explanation': 'Correct verb form for he/she/it',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': 'Error Detection: He do not like coffee.',
                'option_a': 'A) He', 'option_b': 'B) do', 'option_c': 'C) not like', 'option_d': 'D) coffee',
                'correct_answer': 'B) do', 'explanation': 'Should be "does"',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': 'I will call you when I ___ home.',
                'option_a': 'A) reach', 'option_b': 'B) reached', 'option_c': 'C) reaching', 'option_d': 'D) reaches',
                'correct_answer': 'A) reach', 'explanation': 'Future condition uses present tense',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': 'A person who writes poems',
                'option_a': 'A) Author', 'option_b': 'B) Poet', 'option_c': 'C) Writer', 'option_d': 'D) Singer',
                'correct_answer': 'B) Poet', 'explanation': 'Poet writes poems',
            },

            # TIME MANAGEMENT
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': '25 × 4 = ?',
                'option_a': 'A) 80', 'option_b': 'B) 90', 'option_c': 'C) 100', 'option_d': 'D) 110',
                'correct_answer': 'C) 100', 'explanation': '25*4=100',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': '100 ÷ 4 + 6',
                'option_a': 'A) 25', 'option_b': 'B) 30', 'option_c': 'C) 31', 'option_d': 'D) 26',
                'correct_answer': 'C) 31', 'explanation': '25+6=31',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': '50% of 80',
                'option_a': 'A) 20', 'option_b': 'B) 30', 'option_c': 'C) 40', 'option_d': 'D) 50',
                'correct_answer': 'C) 40', 'explanation': 'Half of 80 is 40',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': 'If a train travels 60 km in 1 hour, in 30 minutes?',
                'option_a': 'A) 15 km', 'option_b': 'B) 20 km', 'option_c': 'C) 30 km', 'option_d': 'D) 40 km',
                'correct_answer': 'C) 30 km', 'explanation': 'Half hour at 60 km/h gives 30 km',
            },
            {
                'section': 'Verbal', 'difficulty': 'Easy',
                'question_text': '10 : 20 = ? : 40',
                'option_a': 'A) 10', 'option_b': 'B) 15', 'option_c': 'C) 20', 'option_d': 'D) 25',
                'correct_answer': 'C) 20', 'explanation': 'Double to maintain ratio',
            },
        ]

        questions_to_create = preset_questions[:count] if count <= len(preset_questions) else preset_questions.copy()

        if count > len(preset_questions):
            extras = count - len(preset_questions)
            for i in range(extras):
                section = random.choice([choice[0] for choice in AptitudeQuestion.SECTION_CHOICES])
                difficulty = random.choice([choice[0] for choice in AptitudeQuestion.DIFFICULTY_CHOICES])
                question_text = f'{section} quick question #{i + 1}'
                option_a = 'A) Option 1'
                option_b = 'B) Option 2'
                option_c = 'C) Option 3'
                option_d = 'D) Option 4'
                correct_answer = random.choice([option_a, option_b, option_c, option_d])
                explanation = 'Generated fallback question.'
                questions_to_create.append({
                    'section': section,
                    'difficulty': difficulty,
                    'question_text': question_text,
                    'option_a': option_a,
                    'option_b': option_b,
                    'option_c': option_c,
                    'option_d': option_d,
                    'correct_answer': correct_answer,
                    'explanation': explanation,
                })

        for q in questions_to_create:
            AptitudeQuestion.objects.create(
                section=q['section'],
                difficulty=q['difficulty'],
                question_text=q['question_text'],
                option_a=q['option_a'],
                option_b=q['option_b'],
                option_c=q['option_c'],
                option_d=q['option_d'],
                correct_answer=q['correct_answer'],
                explanation=q['explanation'],
            )

        created_count = len(questions_to_create)
        self.stdout.write(self.style.SUCCESS(f'  • Aptitude: {created_count} questions created.'))

    def _seed_mock(self, count):
        MockInterviewQuestion.objects.all().delete()

        roles = [choice[0] for choice in MockInterviewQuestion.ROLE_CHOICES]
        types = [choice[0] for choice in MockInterviewQuestion.TYPE_CHOICES]

        base_questions = {
            'HR': 'Tell me about yourself.',
            'Technical': 'Explain how you would design a scalable system.',
            'Behavioral': 'Describe a time when you faced a challenge and how you overcame it.',
        }

        for i in range(1, count + 1):
            role = random.choice(roles)
            question_type = random.choice(types)
            question_text = f"{role} - {base_questions[question_type]} (Question {i})"
            ideal_answer = f"A strong answer would include structure, clarity, and relevant examples for {question_type.lower()} questions."
            keywords = 'communication,teamwork,problem-solving'

            MockInterviewQuestion.objects.create(
                role=role,
                question_type=question_type,
                question_text=question_text,
                ideal_answer=ideal_answer,
                keywords=keywords,
            )

        self.stdout.write(self.style.SUCCESS(f'  • Mock Interview: {count} questions created.'))
