from datetime import date
CATEGORIES = ['Food', 'Travel', 'Utilities', 'Stationery', 'Other']
SUBJECTS = ['Maths', 'Science', 'English', 'History', 'Computer']
PASS_MARK = 35
ATTENDANCE_LIMIT = 75
WARNING_LIMIT = 60
TAX_RATE = 0.18
expenses = []
attendance_list = []
students = []
bills = []

def read_int(message, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(message))
            if minimum is not None and value < minimum:
                print('Value is too small. Please try again.')
            elif maximum is not None and value > maximum:
                print('Value is too large. Please try again.')
            else:
                return value
        except ValueError:
            print('Please enter a whole number.')

def read_amount(message, minimum=0.01, maximum=None):
    while True:
        try:
            value = float(input(message))
            if value < minimum or (maximum is not None and value > maximum):
                print('Please enter a value in the allowed range.')
            else:
                return round(value, 2)
        except ValueError:
            print('Please enter a valid number.')

def read_name(message):
    while True:
        value = ' '.join(input(message).strip().split())
        if 2 <= len(value) <= 40 and all((ch.isalpha() or ch.isspace() for ch in value)):
            return value
        print('Name must contain 2 to 40 letters and spaces only.')

def read_text(message, limit=50):
    while True:
        value = input(message).strip()
        if value and len(value) <= limit:
            return value
        print('Please enter some text (maximum', limit, 'characters).')

def read_category():
    while True:
        value = input('Category (Food/Travel/Utilities/Stationery/Other): ').strip().title()
        if value in CATEGORIES:
            return value
        print('Please choose from:', ', '.join(CATEGORIES))

def line():
    print('-' * 68)

def pause():
    input('\nPress Enter to continue...')

def add_expense():
    print('\nADD EXPENSE')
    description = read_text('Description: ')
    category = read_category()
    amount = read_amount('Amount: ')
    expenses.append({'description': description, 'category': category, 'amount': amount, 'date': date.today().isoformat()})
    print('Expense added successfully.')

def show_expenses():
    print('\nALL EXPENSES')
    if not expenses:
        print('No expense records found.')
        return
    print(f"{'No.':<5}{'Description':<22}{'Category':<16}{'Amount':>12}")
    line()
    for number, item in enumerate(expenses, 1):
        print(f"{number:<5}{item['description']:<22}{item['category']:<16}{item['amount']:>12.2f}")
    line()
    print(f"{'Grand total':<43}{sum((x['amount'] for x in expenses)):>12.2f}")

def expense_summary():
    print('\nEXPENSE SUMMARY')
    if not expenses:
        print('No expense records found.')
        return
    category_totals = {category: 0 for category in CATEGORIES}
    for item in expenses:
        category_totals[item['category']] += item['amount']
    print(f"{'Category':<22}{'Total':>14}")
    line()
    for category, total in category_totals.items():
        if total:
            print(f'{category:<22}{total:>14.2f}')
    line()
    print(f"{'Grand total':<22}{sum(category_totals.values()):>14.2f}")
    highest = max(expenses, key=lambda item: item['amount'])
    lowest = min(expenses, key=lambda item: item['amount'])
    print('Highest expense:', highest['description'], '-', f"{highest['amount']:.2f}")
    print('Lowest expense :', lowest['description'], '-', f"{lowest['amount']:.2f}")

def expense_menu():
    while True:
        print('\n1. Add expense\n2. View expenses\n3. Expense summary\n4. Back')
        choice = read_int('Choose (1-4): ', 1, 4)
        if choice == 1:
            add_expense()
        elif choice == 2:
            show_expenses()
        elif choice == 3:
            expense_summary()
        else:
            break

def get_attendance_status(percentage):
    if percentage >= ATTENDANCE_LIMIT:
        return 'Eligible'
    if percentage >= WARNING_LIMIT:
        return 'Warning'
    return 'Shortage'

def add_attendance():
    print('\nMARK ATTENDANCE')
    total_days = read_int('Total working days: ', 1)
    people = read_int('Number of people: ', 1)
    for _ in range(people):
        person_name = read_name('\nPerson name: ')
        person_id = read_text('Person ID: ', 20)
        present_days = read_int('Days present: ', 0, total_days)
        percentage = round(present_days / total_days * 100, 2)
        status = get_attendance_status(percentage)
        attendance_list.append({'name': person_name, 'id': person_id, 'total': total_days, 'present': present_days, 'percentage': percentage, 'status': status})
        print(f'Saved: {percentage:.2f}% - {status}')

def show_attendance():
    print('\nATTENDANCE RECORDS')
    if not attendance_list:
        print('No attendance records found.')
        return
    print(f"{'Name':<18}{'ID':<12}{'Total':>8}{'Present':>10}{'Percent':>11}  Status")
    line()
    for item in attendance_list:
        print(f"{item['name']:<18}{item['id']:<12}{item['total']:>8}{item['present']:>10}{item['percentage']:>10.2f}%  {item['status']}")

def attendance_summary():
    print('\nATTENDANCE SUMMARY')
    if not attendance_list:
        print('No attendance records found.')
        return
    percentages = [item['percentage'] for item in attendance_list]
    highest = max(attendance_list, key=lambda item: item['percentage'])
    lowest = min(attendance_list, key=lambda item: item['percentage'])
    print('Total people       :', len(attendance_list))
    print(f'Average attendance: {sum(percentages) / len(percentages):.2f}%')
    print(f"Highest attendance: {highest['name']} ({highest['percentage']:.2f}%)")
    print(f"Lowest attendance : {lowest['name']} ({lowest['percentage']:.2f}%)")
    for status in ['Eligible', 'Warning', 'Shortage']:
        count = sum((item['status'] == status for item in attendance_list))
        print(f'{status:<10}: {count}')

def attendance_menu():
    while True:
        print('\n1. Mark attendance\n2. View attendance\n3. Attendance summary\n4. Back')
        choice = read_int('Choose (1-4): ', 1, 4)
        if choice == 1:
            add_attendance()
        elif choice == 2:
            show_attendance()
        elif choice == 3:
            attendance_summary()
        else:
            break

def find_grade(percentage):
    if percentage >= 90:
        return ('A+', 'Outstanding')
    elif percentage >= 80:
        return ('A', 'Excellent')
    elif percentage >= 70:
        return ('B', 'Very Good')
    elif percentage >= 60:
        return ('C', 'Good')
    elif percentage >= 50:
        return ('D', 'Satisfactory')
    elif percentage >= 35:
        return ('E', 'Pass')
    return ('F', 'Fail')

def print_report_card(student):
    print('\n' + '=' * 48)
    print('                    REPORT CARD')
    print('=' * 48)
    print('Student:', student['name'])
    line()
    print(f"{'Subject':<25}{'Marks':>10}")
    for subject, mark in zip(student['subjects'], student['marks']):
        print(f'{subject:<25}{mark:>10.2f}')
    line()
    print(f"Total      : {student['total']:.2f} / {student['maximum']:.2f}")
    print(f"Average    : {student['average']:.2f}")
    print(f"Percentage : {student['percentage']:.2f}%")
    print(f"Grade      : {student['grade']} - {student['remark']}")
    print('Result     :', student['result'])
    print('=' * 48)

def add_student():
    print('\nENTER STUDENT MARKS')
    student_name = read_name('Student name: ')
    count = read_int('Number of subjects (1-20): ', 1, 20)
    subject_names = []
    marks = []
    for number in range(count):
        if number < len(SUBJECTS):
            default = SUBJECTS[number]
        else:
            default = 'Subject ' + str(number + 1)
        subject = input(f'Subject {number + 1} [{default}]: ').strip() or default
        subject_names.append(subject)
        marks.append(read_amount('Marks (0-100): ', 0, 100))
    total = sum(marks)
    maximum = count * 100
    average = total / count
    percentage = total / maximum * 100
    grade, remark = find_grade(percentage)
    result = 'FAIL' if any((mark < PASS_MARK for mark in marks)) else 'PASS'
    student = {'name': student_name, 'subjects': subject_names, 'marks': marks, 'total': total, 'maximum': maximum, 'average': average, 'percentage': percentage, 'grade': grade, 'remark': remark, 'result': result}
    students.append(student)
    print('Marks saved successfully.')
    print_report_card(student)

def show_student_reports():
    if not students:
        print('No student records found.')
        return
    for student in students:
        print_report_card(student)

def class_summary():
    print('\nCLASS SUMMARY')
    if not students:
        print('No student records found.')
        return
    topper = max(students, key=lambda item: item['percentage'])
    average = sum((item['percentage'] for item in students)) / len(students)
    passed = sum((item['result'] == 'PASS' for item in students))
    failed = len(students) - passed
    print('Total students :', len(students))
    print(f'Class average  : {average:.2f}%')
    print(f"Topper         : {topper['name']} ({topper['percentage']:.2f}%)")
    print('Pass count     :', passed)
    print('Fail count     :', failed)

def grading_menu():
    while True:
        print('\n1. Add student marks\n2. View report cards\n3. Class summary\n4. Back')
        choice = read_int('Choose (1-4): ', 1, 4)
        if choice == 1:
            add_student()
        elif choice == 2:
            show_student_reports()
        elif choice == 3:
            class_summary()
        else:
            break

def discount_rate(subtotal):
    if subtotal >= 10000:
        return 0.15
    elif subtotal >= 5000:
        return 0.1
    elif subtotal >= 1000:
        return 0.05
    return 0.0

def create_bill():
    print('\nCREATE CUSTOMER BILL')
    customer = read_name('Customer name: ')
    bill_number = 'B-' + str(len(bills) + 1).zfill(4)
    items = []
    print("Enter item details. Type 'done' when all items are entered.")
    while True:
        item_name = input('Item name: ').strip()
        if item_name.lower() == 'done':
            break
        if not item_name:
            print('Item name cannot be empty.')
            continue
        price = read_amount('Unit price: ')
        quantity = read_int('Quantity: ', 1)
        items.append({'name': item_name, 'price': price, 'quantity': quantity, 'total': price * quantity})
    if not items:
        print('No items added. Bill was not created.')
        return
    subtotal = sum((item['total'] for item in items))
    rate = discount_rate(subtotal)
    discount = round(subtotal * rate, 2)
    taxable = round(subtotal - discount, 2)
    tax = round(taxable * TAX_RATE, 2)
    grand_total = round(taxable + tax, 2)
    bill = {'number': bill_number, 'date': date.today().isoformat(), 'customer': customer, 'items': items, 'subtotal': subtotal, 'discount': discount, 'tax': tax, 'total': grand_total}
    bills.append(bill)
    print('\n' + '=' * 62)
    print('                         INVOICE')
    print('=' * 62)
    print(f"Bill No: {bill_number:<25}Date: {bill['date']}")
    print('Customer:', customer)
    line()
    print(f"{'Item':<25}{'Price':>10}{'Qty':>7}{'Total':>12}")
    for item in items:
        print(f"{item['name']:<25}{item['price']:>10.2f}{item['quantity']:>7}{item['total']:>12.2f}")
    line()
    print(f"{'Subtotal':<42}{subtotal:>12.2f}")
    print(f"{'Discount (' + str(int(rate * 100)) + '%)':<42}{discount:>12.2f}")
    print(f"{'Taxable amount':<42}{taxable:>12.2f}")
    print(f"{'Tax (18%)':<42}{tax:>12.2f}")
    line()
    print(f"{'GRAND TOTAL':<42}{grand_total:>12.2f}")
    print('=' * 62)
    print('Thank you for your purchase!')

def show_bills():
    print('\nSAVED BILLS')
    if not bills:
        print('No bills found.')
        return
    print(f"{'Bill No.':<14}{'Customer':<22}{'Date':<15}{'Total':>12}")
    line()
    for bill in bills:
        print(f"{bill['number']:<14}{bill['customer']:<22}{bill['date']:<15}{bill['total']:>12.2f}")

def billing_menu():
    while True:
        print('\n1. Create bill\n2. View saved bills\n3. Back')
        choice = read_int('Choose (1-3): ', 1, 3)
        if choice == 1:
            create_bill()
        elif choice == 2:
            show_bills()
        else:
            break

def make_report(report_type):
    rows = ['=' * 60, report_type.upper() + ' REPORT', 'Date: ' + date.today().isoformat(), '=' * 60]
    if report_type == 'Expense':
        if not expenses:
            rows.append('No records available.')
        for item in expenses:
            rows.append(f"{item['description']:<22} {item['category']:<15}{item['amount']:>10.2f}")
        if expenses:
            rows.append(f"Grand total: {sum((x['amount'] for x in expenses)):.2f}")
    elif report_type == 'Attendance':
        if not attendance_list:
            rows.append('No records available.')
        for item in attendance_list:
            rows.append(f"{item['name']:<20} {item['percentage']:>7.2f}%  {item['status']}")
    elif report_type == 'Grading':
        if not students:
            rows.append('No records available.')
        for item in students:
            rows.append(f"{item['name']:<20} {item['percentage']:>7.2f}%  {item['grade']}  {item['result']}")
    elif report_type == 'Billing':
        if not bills:
            rows.append('No records available.')
        for item in bills:
            rows.append(f"{item['number']:<12} {item['customer']:<22}{item['total']:>10.2f}")
    rows.append('=' * 60)
    return '\n'.join(rows)

def export_report(report_type):
    report = make_report(report_type)
    print('\n' + report)
    filename = report_type.lower() + '_report.txt'
    try:
        with open(filename, 'w', encoding='utf-8') as output:
            output.write(report)
        print('Report saved as', filename)
    except OSError:
        print('The report could not be saved.')

def reports_menu():
    while True:
        print('\n1. Expense report\n2. Attendance report')
        print('3. Grading report\n4. Billing report\n5. Back')
        choice = read_int('Choose (1-5): ', 1, 5)
        if choice == 1:
            export_report('Expense')
        elif choice == 2:
            export_report('Attendance')
        elif choice == 3:
            export_report('Grading')
        elif choice == 4:
            export_report('Billing')
        else:
            break

def main():
    print('Welcome to Expense, Attendance, Grading and Billing System')
    while True:
        print('\n' + '=' * 60)
        print('       EXPENSE | ATTENDANCE | GRADING | BILLING')
        print('=' * 60)
        print('1. Expense Management')
        print('2. Attendance Management')
        print('3. Grading System')
        print('4. Billing System')
        print('5. View Reports')
        print('6. Exit')
        choice = read_int('Enter your choice (1-6): ', 1, 6)
        if choice == 1:
            expense_menu()
        elif choice == 2:
            attendance_menu()
        elif choice == 3:
            grading_menu()
        elif choice == 4:
            billing_menu()
        elif choice == 5:
            reports_menu()
        else:
            print('Thank you for using the system. Goodbye!')
            break
if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nProgram closed safely. Goodbye!')
