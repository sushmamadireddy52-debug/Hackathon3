from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone

from accounts.models import UserProfile
from assignments.models import Assignment
from attendance.models import AttendanceRecord
from courses.models import Course, CourseTopic
from quiz.models import Choice, Question, Quiz, QuizAttempt
from results.models import Result
from student.models import StudentProfile
from teacher.models import TeacherProfile


class Command(BaseCommand):
    help = 'Seed the database with demo data for EduNova.'

    def handle(self, *args, **options):
        self.stdout.write('Seeding demo data...')

        teacher_user, _ = User.objects.get_or_create(
            username='teacher1',
            defaults={'email': 'teacher1@edunova.test', 'first_name': 'Asha', 'last_name': 'Kumar'}
        )
        teacher_user.set_password('teacherpass')
        teacher_user.save()
        teacher_profile, _ = TeacherProfile.objects.get_or_create(user=teacher_user)
        teacher_profile.expertise = 'Computer Science'
        teacher_profile.save()

        student_user, _ = User.objects.get_or_create(
            username='student1',
            defaults={'email': 'student1@edunova.test', 'first_name': 'Arjun', 'last_name': 'Reddy'}
        )
        student_user.set_password('studentpass')
        student_user.save()
        student_profile, _ = StudentProfile.objects.get_or_create(user=student_user)
        student_profile.streak_days = 12
        student_profile.completed_assignments = 5
        student_profile.completed_quizzes = 3
        student_profile.points = 820
        student_profile.save()

        courses = [
            {
                'title': 'Python for Beginners',
                'slug': 'python-for-beginners',
                'description': 'Build core Python skills and become confident with hands-on lessons.',
                'duration_hours': 18,
                'level': 'Beginner',
            },
            {
                'title': 'Web Development Fundamentals',
                'slug': 'web-development-fundamentals',
                'description': 'Learn HTML, CSS and JavaScript for creating professional websites.',
                'duration_hours': 24,
                'level': 'Intermediate',
            },
            {
                'title': 'Data Structures & Algorithms',
                'slug': 'data-structures-algorithms',
                'description': 'Understand essential algorithms, complexity, and real-world problem solving.',
                'duration_hours': 20,
                'level': 'Advanced',
            },
        ]

        created_courses = []
        for course_data in courses:
            course, created = Course.objects.get_or_create(
                slug=course_data['slug'],
                defaults={
                    'title': course_data['title'],
                    'description': course_data['description'],
                    'duration_hours': course_data['duration_hours'],
                    'level': course_data['level'],
                    'instructor': teacher_profile,
                    'active': True,
                },
            )
            topic_map = {
                'python-for-beginners': [
                    ('Python setup and syntax', (
                        'Install Python, run scripts, and learn basic syntax.',
                        '''This topic covers installing Python on macOS, Windows, and Linux, running scripts from the command line, and using the interactive REPL. You will learn about Python file structure, the significance of indentation, comment syntax, and writing simple programs. Basic errors and debugging techniques (syntax errors, tracebacks) are introduced, along with best practices for organizing code into modules and scripts.'''
                    )),
                    ('Variables and data types', (
                        'Understand numbers, strings, booleans, and type conversion.',
                        '''Detailed overview of Python's built-in data types: integers, floats, strings, booleans, and None. Topics include variable naming conventions, mutability vs immutability, and casting between types using `int()`, `float()`, and `str()`. Examples show arithmetic operations, string interpolation and formatting, boolean logic, and common pitfalls like division behavior and implicit type coercion.''' 
                    )),
                    ('Control flow', (
                        'Use if statements, loops, and logical operations.',
                        '''Covers conditional statements (`if`, `elif`, `else`) with practical examples, boolean expressions, and operator precedence. Looping constructs include `for` and `while`, use of `range()`, iterating over sequences, and loop control statements (`break`, `continue`, `else` on loops). Also introduces comprehension syntax for lists and dictionaries to write concise iterators and common patterns to avoid off-by-one errors.'''
                    )),
                    ('Functions and modules', (
                        'Write reusable code with functions and import modules.',
                        '''Introduces function definitions, parameters (positional, keyword, default), return values, and variable scope. Explains docstrings, type hints, and simple testing with asserts. Module creation and importing (`import x`, `from x import y`) are covered, along with package structure (using `__init__.py`), and common standard library modules such as `math`, `datetime`, and `os`. Best practices for organizing reusable code are emphasized.'''
                    )),
                    ('Lists and dictionaries', (
                        'Manage collections of data with lists, tuples, and dicts.',
                        '''Explores Python collection types: lists, tuples, sets, and dictionaries. Topics include indexing, slicing, mutating lists, tuple immutability, and common list methods (`append`, `extend`, `pop`, `insert`). Dictionary usage covers key/value access, iteration, `get()` and default values, nested structures, and when to choose each collection type. Performance considerations and basic use-cases are shown.'''
                    )),
                    ('File input/output', (
                        'Read from and write to files with Python.',
                        '''Demonstrates opening, reading, writing, and closing files using `open()` and context managers (`with` statement) to ensure resources are properly released. Covers text vs binary modes, common file operations, handling CSV data with the `csv` module, and basic error handling for file operations. Also shows how to work with file paths using `pathlib` for cross-platform compatibility.'''
                    )),
                    ('Basic object-oriented concepts', (
                        'Learn classes, objects, and methods.',
                        '''Introduces classes, instances, attributes, and methods. Covers `__init__`, instance vs class variables, inheritance, method overriding, and `__repr__` / `__str__` for debugging. Demonstrates encapsulation, simple design patterns, and when OOP helps structure larger programs. Includes small examples building reusable components (e.g., a `Student` class).''' 
                    )),
                ],
                'web-development-fundamentals': [
                    ('HTML structure', (
                        'Build clean page layouts using modern HTML tags.',
                        '''Covers semantic HTML elements (`header`, `nav`, `main`, `section`, `article`, `footer`) and their roles in accessibility and SEO. Shows document structure, headings, paragraphs, lists, links, images, and embedding media. Also explains form elements and how HTML maps to the DOM.'''
                    )),
                    ('CSS styling', (
                        'Style pages with typography, colors, and spacing.',
                        '''Explains CSS fundamentals: selectors, specificity, box model (margin, border, padding), layout techniques (flexbox and grid), responsive typography, and managing color and contrast. Demonstrates organizing styles with classes, using variables (custom properties), and improving maintainability with consistent naming conventions.'''
                    )),
                    ('Responsive design', (
                        'Create layouts that adapt to different screen sizes.',
                        '''Shows mobile-first design, media queries, flexible grids, and responsive images. Discusses breakpoints strategy, using relative units (`em`, `rem`, `%`), and progressive enhancement. Provides examples for common layout patterns: navbars, cards, and multi-column content adapting across devices.'''
                    )),
                    ('JavaScript basics', (
                        'Use variables, functions, and events in the browser.',
                        '''Introduces core JavaScript concepts: variables, data types, functions, scope, and events. Covers DOM events, event listeners, basic debugging with the console, and manipulating element attributes and classes. Looks at modern syntax (ES6+) including `let`, `const`, arrow functions, template literals, and modules.'''
                    )),
                    ('DOM manipulation', (
                        'Update page content dynamically with JavaScript.',
                        '''Demonstrates selecting elements, reading/writing content, creating and inserting nodes, and handling user-driven interaction. Teaches debouncing, event delegation, and safely updating the DOM. Also touches on accessibility considerations when modifying dynamic content.'''
                    )),
                    ('Forms and validation', (
                        'Collect user input and handle form data.',
                        '''Covers form element types, form submission flow, capturing data with `FormData`, client-side validation using HTML5 constraints and custom JavaScript checks, and preventing default submission for AJAX-style flows. Discusses security basics like sanitizing input and avoiding XSS when rendering submitted content.'''
                    )),
                ],
                'data-structures-algorithms': [
                    ('Arrays and linked lists', (
                        'Understand core linear data structures.',
                        '''Compares arrays (random access, contiguous memory) and linked lists (nodes with pointers). Shows how operations like insert, delete, and traversal differ in complexity.

Example: array traversal (Python):

```python
arr = [1, 2, 3, 4]
for i in range(len(arr)):
    print(arr[i])
```

Singly linked list node and traversal (Python):

```python
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

cur = head
while cur:
    print(cur.val)
    cur = cur.next
```

Insertion at head (O(1)) and at tail (O(n)) are illustrated above. Use arrays for random access and linked lists for cheap insert/delete at known positions.'''
                    )),
                    ('Stacks and queues', (
                        'Implement stack and queue behavior in real scenarios.',
                        '''Explains LIFO (stack) and FIFO (queue) structures, use-cases such as backtracking and task scheduling, and how to implement them using arrays/lists or linked lists. Covers common operations with complexity analysis and practical examples.'''
                    )),
                    ('Searching algorithms', (
                        'Learn linear and binary search techniques.',
                        '''Introduces linear search and binary search, including preconditions (sorted data for binary search), implementation details, and step-by-step walkthroughs. Compares performance and explains why binary search achieves logarithmic time complexity.'''
                    )),
                    ('Sorting algorithms', (
                        'Compare bubble, selection, and merge sort.',
                        '''Presents simple sorting algorithms (bubble, selection, insertion) for learning purposes, then moves to efficient algorithms (merge sort, quicksort). Discusses stability, space/time trade-offs, and practical considerations for choosing a sort in real code.'''
                    )),
                    ('Trees and graphs', (
                        'Explore hierarchical and network structures.',
                        '''Introduces tree terminology (root, leaf, children), binary search trees, tree traversal algorithms (preorder, inorder, postorder), and basic graph concepts (vertices, edges, directed vs undirected). Covers breadth-first and depth-first search with examples and typical applications.'''
                    )),
                    ('Time complexity', (
                        'Analyze performance using Big-O notation.',
                        '''Teaches how to reason about time and space complexity, common complexity classes (O(1), O(n), O(n log n), O(n^2)), and examples of analyzing simple loops and nested loops. Provides tips for spotting inefficiencies and basic optimization strategies.'''
                    )),
                ],
            }
            for index, (topic_title, topic_desc) in enumerate(topic_map.get(course.slug, []), start=1):
                # topic_desc may be a tuple (short_desc, full_content) or a string
                short_desc = topic_desc
                full_content = ''
                if isinstance(topic_desc, (list, tuple)) and len(topic_desc) >= 2:
                    short_desc = topic_desc[0]
                    full_content = topic_desc[1]
                topic_obj, created = CourseTopic.objects.get_or_create(
                    course=course,
                    title=topic_title,
                    defaults={'description': short_desc, 'content': full_content, 'order': index},
                )
                # Ensure slug is populated for pre-existing topics
                if created or not getattr(topic_obj, 'slug', None):
                    if not topic_obj.description:
                        topic_obj.description = short_desc
                    if full_content:
                        topic_obj.content = full_content
                    topic_obj.order = index
                    topic_obj.save()
            created_courses.append(course)
            self.stdout.write(self.style.SUCCESS(f'Created course: {course.title}'))

        student_profile.enrolled_courses.set(created_courses)

        assignments_data = [
            {'title': 'Intro to Python', 'course': created_courses[0], 'due_date': timezone.now().date(), 'total_marks': 100},
            {'title': 'Styling a Landing Page', 'course': created_courses[1], 'due_date': timezone.now().date() + timezone.timedelta(days=7), 'total_marks': 80},
            {'title': 'Binary Search Practice', 'course': created_courses[2], 'due_date': timezone.now().date() + timezone.timedelta(days=10), 'total_marks': 120},
        ]
        for assignment_data in assignments_data:
            Assignment.objects.get_or_create(
                title=assignment_data['title'],
                course=assignment_data['course'],
                defaults={
                    'description': assignment_data['title'] + ' description',
                    'due_date': assignment_data['due_date'],
                    'total_marks': assignment_data['total_marks'],
                    'published': True,
                },
            )

        attendance_data = [
            {'course': created_courses[0], 'date': timezone.now().date(), 'status': 'Present'},
            {'course': created_courses[1], 'date': timezone.now().date() - timezone.timedelta(days=1), 'status': 'Present'},
            {'course': created_courses[2], 'date': timezone.now().date() - timezone.timedelta(days=2), 'status': 'Absent'},
        ]
        for record in attendance_data:
            AttendanceRecord.objects.get_or_create(
                student=student_profile,
                course=record['course'],
                date=record['date'],
                defaults={'status': record['status']},
            )

        quiz_data = [
            {'title': 'Python Basics Quiz', 'course': created_courses[0]},
            {'title': 'HTML & CSS Quiz', 'course': created_courses[1]},
        ]
        quizzes = []
        for quiz_info in quiz_data:
            quiz, _ = Quiz.objects.get_or_create(
                title=quiz_info['title'],
                course=quiz_info['course'],
                defaults={'active': True},
            )
            quizzes.append(quiz)

        for quiz in quizzes:
            question, _ = Question.objects.get_or_create(
                quiz=quiz,
                text='What is the output of print("Hello World")?',
                defaults={'order': 1},
            )
            Choice.objects.get_or_create(question=question, text='Prints Hello World', is_correct=True)
            Choice.objects.get_or_create(question=question, text='Displays Error', is_correct=False)

        result, _ = Result.objects.get_or_create(
            student=student_profile,
            course=created_courses[0],
            defaults={'score': 92.5, 'grade': 'A', 'updated_at': timezone.now()},
        )
        QuizAttempt.objects.get_or_create(
            quiz=quizzes[0],
            student=student_profile,
            defaults={'score': 88.0},
        )

        UserProfile.objects.get_or_create(user=teacher_user, defaults={'role': 'teacher', 'display_name': 'Asha Kumar'})
        UserProfile.objects.get_or_create(user=student_user, defaults={'role': 'student', 'display_name': 'Arjun Reddy'})

        self.stdout.write(self.style.SUCCESS('Demo data seeded successfully.'))
