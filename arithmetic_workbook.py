from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
import random

# Function to generate problems
def generate_problems(operation, count=20):
    problems = []
    answers = []
    seen_problems = set()  # Track problems to avoid duplicates
    target_count = count if operation != "mixed" else count - 1  # Reserve 1 slot for riddle in mixed
    while len(problems) < target_count:
        if operation == "addition":
            a, b = random.randint(10, 999), random.randint(10, 999)
            prob = f"{a} + {b} ="
            ans = str(a + b)
        elif operation == "subtraction":
            a = random.randint(20, 999)
            b = random.randint(10, a - 1)
            prob = f"{a} - {b} ="
            ans = str(a - b)
        elif operation == "multiplication":
            a, b = random.randint(10, 99), random.randint(10, 99)
            prob = f"{a} × {b} ="
            ans = str(a * b)
        elif operation == "division":
            divisor = random.randint(10, 99)
            quotient = random.randint(10, 99)
            dividend = quotient * divisor  # 100 to 9801, 3/4 digits
            prob = f"{dividend} ÷ {divisor} ="
            ans = str(quotient)
        elif operation == "mixed":
            ops = ["addition", "subtraction", "multiplication", "division"]
            op = random.choice(ops)
            if op == "addition":
                a, b = random.randint(100, 999), random.randint(100, 999)
                prob = f"{a} + {b} ="
                ans = str(a + b)
            elif op == "subtraction":
                a = random.randint(200, 999)
                b = random.randint(100, a - 1)
                prob = f"{a} - {b} ="
                ans = str(a - b)
            elif op == "multiplication":
                a, b = random.randint(20, 99), random.randint(20, 99)
                prob = f"{a} × {b} ="
                ans = str(a * b)
            else:
                divisor = random.randint(20, 99)
                quotient = random.randint(20, 99)
                dividend = quotient * divisor
                prob = f"{dividend} ÷ {divisor} ="
                ans = str(quotient)
        if prob not in seen_problems:  # Only add if not a duplicate
            seen_problems.add(prob)
            problems.append(prob)
            answers.append(ans)
    return problems, answers

# Function to draw a copyright page
def draw_copyright_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    c.drawCentredString(width / 2, height - 2 * inch, "Copyright © 2025 William Nagel")
    c.drawCentredString(width / 2, height - 2.5 * inch, "All rights reserved.")
    c.drawCentredString(width / 2, height - 3 * inch, "Published by William Nagel")
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw a dedication page
def draw_dedication_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    c.drawCentredString(width / 2, height / 2, "To young mathematicians everywhere, may you find joy in numbers!")
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw a table of contents page
def draw_table_of_contents_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_x, offset_y = margin, height - 2 * inch
    right_x = width - margin
    c.drawCentredString(width / 2, offset_y, "Table of Contents")
    c.drawString(offset_x, offset_y - 50, "Addition Practice")
    c.drawRightString(right_x, offset_y - 50, "Pages 5–14")
    c.drawString(offset_x, offset_y - 70, "Subtraction Practice")
    c.drawRightString(right_x, offset_y - 70, "Pages 15–24")
    c.drawString(offset_x, offset_y - 90, "Multiplication Practice")
    c.drawRightString(right_x, offset_y - 90, "Pages 25–34")
    c.drawString(offset_x, offset_y - 110, "Division Practice")
    c.drawRightString(right_x, offset_y - 110, "Pages 35–44")
    c.drawString(offset_x, offset_y - 130, "Mixed Review")
    c.drawRightString(right_x, offset_y - 130, "Pages 45–54")
    c.drawString(offset_x, offset_y - 150, "Answer Key for Addition")
    c.drawRightString(right_x, offset_y - 150, "Pages 55–64")
    c.drawString(offset_x, offset_y - 170, "Answer Key for Subtraction")
    c.drawRightString(right_x, offset_y - 170, "Pages 65–74")
    c.drawString(offset_x, offset_y - 190, "Answer Key for Multiplication")
    c.drawRightString(right_x, offset_y - 190, "Pages 75–84")
    c.drawString(offset_x, offset_y - 210, "Answer Key for Division")
    c.drawRightString(right_x, offset_y - 210, "Pages 85–94")
    c.drawString(offset_x, offset_y - 230, "Answer Key for Mixed Review")
    c.drawRightString(right_x, offset_y - 230, "Pages 95–104")
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw an introduction page
def draw_introduction_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_y = height - 2 * inch
    lines = [
        "Welcome to the Arithmetic Adventure Workbook!",
        "This book is designed to help young learners master",
        "addition, subtraction, multiplication, and division",
        "through fun and engaging practice problems.",
        "Each section contains 10 pages of targeted practice,",
        "followed by mixed review pages with riddles to",
        "challenge your brain. Use the progress tracker to",
        "mark your achievements. Happy calculating!"
    ]
    for i, line in enumerate(lines):
        c.drawCentredString(width / 2, offset_y - i * 20, line)
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw a problem page
def draw_problem_page(c, title, problems, page_num, absolute_page):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_x, offset_y = margin, height - margin
    c.drawString(offset_x, offset_y, title)
    c.drawString(offset_x, offset_y - 30, f"Page {page_num}")
    # Draw 20 problems in one column, double-spaced
    for i, prob in enumerate(problems):
        c.drawString(offset_x, offset_y - 50 - i * 30, f"{i+1}. {prob}")
    if "Mixed" in title:
        c.drawString(offset_x, offset_y - 650, "Progress Tracker: Color a box for each problem solved!")
        for i in range(10):
            c.rect(offset_x + i * 20, offset_y - 670, 15, 15)
        for i in range(10):
            c.rect(offset_x + i * 20, offset_y - 690, 15, 15)
    c.drawCentredString(width / 2, margin, f"Page {absolute_page}")
    c.showPage()

# Function to draw answer key for one operation
def draw_answer_page(c, title, answers_list, start_page):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_x, offset_y = margin, height - margin
    c.drawString(offset_x, offset_y, f"Answer Key: {title}")
    # Draw answers in one column, double-spaced
    for page_num, answers in enumerate(answers_list, 1):
        c.drawString(offset_x, offset_y - 30, f"Page {page_num}")
        for i, ans in enumerate(answers):
            c.drawString(offset_x + 20, offset_y - 50 - i * 30, f"{i+1}. {ans}")
        c.drawCentredString(width / 2, margin, f"Page {start_page + page_num - 1}")
        c.showPage()
    return start_page + len(answers_list)

# Main generation
c = canvas.Canvas("arithmetic_workbook_interior.pdf", pagesize=letter)
answers_dict = {"Addition": [], "Subtraction": [], "Multiplication": [], "Division": [], "Mixed Review": []}
riddles = [
    "I am the sum of 345 and 678. What am I?",
    "I am the difference when 987 is subtracted from 1256. What am I?",
    "I am the product of 45 and 67. What am I?",
    "I am the quotient when 4320 is divided by 48. What am I?",
    "I am the sum of 567 and 789. What am I?",
    "I am the difference when 654 is subtracted from 987. What am I?",
    "I am the product of 34 and 89. What am I?",
    "I am the quotient when 5760 is divided by 72. What am I?",
    "I am the sum of 234 and 567. What am I?",
    "I am the difference when 876 is subtracted from 1209. What am I?"
]
riddle_answers = ["1023", "269", "3015", "90", "1356", "333", "3026", "80", "801", "333"]

# Front matter pages
draw_copyright_page(c, 1)
draw_dedication_page(c, 2)
draw_table_of_contents_page(c, 3)
draw_introduction_page(c, 4)

# Generate activity pages (10 per operation, 10 mixed review)
operations = ["Addition"] * 10 + ["Subtraction"] * 10 + ["Multiplication"] * 10 + ["Division"] * 10 + ["Mixed Review"] * 10
page_counts = {"Addition": 0, "Subtraction": 0, "Multiplication": 0, "Division": 0, "Mixed Review": 0}
absolute_page = 5
for i, op in enumerate(operations):
    op_key = op.lower().replace(" review", "")
    page_counts[op] += 1
    page_num = page_counts[op]
    problems, answers = generate_problems(op_key)
    title = f"{op} Practice" if op != "Mixed Review" else f"Mixed Review {page_num}"
    if op == "Mixed Review":
        problems.append(riddles[page_num-1])  # Use page_num-1 to map to riddles[0-9]
        answers.append(riddle_answers[page_num-1])
    draw_problem_page(c, title, problems, page_num, absolute_page)
    answers_dict[op].append(answers)
    absolute_page += 1

# Generate answer key
absolute_page = 55
for op in ["Addition", "Subtraction", "Multiplication", "Division", "Mixed Review"]:
    absolute_page = draw_answer_page(c, op, answers_dict[op], absolute_page)

# Save the PDF
c.save()

print("Interior PDF generated: arithmetic_workbook_interior.pdf")