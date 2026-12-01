
from bisect import bisect_right


# Lesson starting pages from Notes.pdf table of contents.
# All page numbers are one-based PDF page numbers.

LESSONS = [
    (3, "Introduction"),
    (6, "The Nature and Importance of Entrepreneurship"),
    (8, "Entrepreneurial Process/Start up"),
    (13, "The Entrepreneurial and Intrapreneurial Mind"),
    (15, "The Entrepreneurial and Intrapreneurial Mind (Contd.)"),
    (18, "The Entrepreneurial and Intrapreneurial Mind (Contd.)"),
    (20, "The Entrepreneurial and Intrapreneurial Mind (Contd.)"),
    (22, "The Individual Entrepreneur"),
    (24, "The Individual Entrepreneur (Contd.)"),
    (26, "The Individual Entrepreneur (Contd.)"),
    (29, "International Entrepreneurial Opportunities"),
    (33, "International Entrepreneurial Opportunities"),
    (35, "International Entrepreneurial Opportunities (Contd.)"),
    (37, "International Entrepreneurial Opportunities (Contd.)"),
    (39, "International Entrepreneurial Opportunities (Contd.)"),
    (40, "Creativity and Business Idea"),
    (43, "Creativity and the Business Idea"),
    (46, "Legal Issues for the Entrepreneur"),
    (49, "Legal Issues for Entrepreneur (Contd.)"),
    (52, "Legal Issues for the Entrepreneur (Contd.)"),
    (54, "Creating and Starting the Venture"),
    (56, "Creating and Starting the Business Venture (Contd.)"),
    (58, "Creating and Starting the Venture (Continued)"),
    (60, "Creating and Starting the Business Plan (Continued)"),
    (62, "The Marketing Plan"),
    (65, "The Marketing Mix"),
    (68, "The Organizational Plan"),
    (70, "The Organizational Plan (Continued)"),
    (72, "The Organization Plan (Contd.)"),
    (75, "The Financial Plan"),
    (77, "The Financial Plan (Continued)"),
    (81, "Pro Forma Sources and Uses of Funds"),
    (83, "Pro Forma Sources and Uses of Funds"),
    (85, "Bank Lending Decision"),
    (87, "Sources of Capital"),
    (89, "Sources of Capital (Contd.)"),
    (91, "Capital Sources in Pakistan"),
    (95, "Preparing for the New Venture Launch: Early Management Decisions (Contd.)"),
    (96, "Preparing for the New Venture Launch: Early Management Decisions (Contd.)"),
    (97, "Preparing for the New Venture Launch: Early Management Decisions (Contd.)"),
    (99, "Preparing for the New Venture Launch: Early Management Decisions (Contd.)"),
    (102, "Preparing for the New Venture Launch: Early Management Decisions (Contd.)"),
    (103, "New Venture Expansion Strategies and Issues"),
    (105, "New Venture Expansion Strategies and Issues (Contd.)"),
    (108, "Entrepreneurship and Pakistan"),
]


START_PAGES = [lesson[0] for lesson in LESSONS]


def get_lesson_metadata(pdf_page: int):

    index = bisect_right(
        START_PAGES,
        pdf_page
    ) - 1

    if index < 0:
        return {
            "lesson_number": 0,
            "lesson_title": "Table of Contents"
        }

    start_page, lesson_title = LESSONS[index]

    return {
        "lesson_number": index + 1,
        "lesson_title": lesson_title
    }


def enrich_metadata(documents):

    for document in documents:

        pdf_page = document.metadata["pdf_page"]

        lesson_data = get_lesson_metadata(pdf_page)

        document.metadata.update(lesson_data)

    return documents
