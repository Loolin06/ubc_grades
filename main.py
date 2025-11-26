from Booking.bot import Bot
from prettytable import PrettyTable

with Bot() as bot:
    bot.load_page()
    running = True
    year = "0"
    session = ""
    course_code = "Gibberish"
    while running:
        while not year.isnumeric() or not 2021 <= int(year) <= 2024:
            year = input("Year: ")
        while not session.upper() in ["S", "W"]:
            session = input("Session: (S or W)").upper()
        term_code = year + session
        bot.select_session(term_code)
        while not bot.if_course_exists(course_code):
            course_code = input("Enter the course code or description: ")
        course_list = bot.get_courses()
        table = PrettyTable(field_names=["Course Code", "Course Name",
                                         "Average", "Enrolled", "Median", "High", "Low",
                                         "Pre-requisites", "Co-requisites"])
        table.add_rows(course_list)
        print(table)
        break








