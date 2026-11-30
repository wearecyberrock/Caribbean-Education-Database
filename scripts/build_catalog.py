"""Builds data/catalog.json: the roadmap (levels and subjects) and every item the site can search.

Items are: syllabus topic maps, past-paper slots (status "wanted" until the file and its AI-readable copy are
added), and generated content (always generated: true). Run: python3 scripts/build_catalog.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LEVELS = [
    {"id": "basic", "name": "Basic School", "age": "3-5", "blurb": "Early childhood: letters, numbers, shapes, colours."},
    {"id": "primary", "name": "Primary", "age": "6-12", "blurb": "Grades 1-6 and the exit exams: PEP (Jamaica), SEA (Trinidad and Tobago), Common Entrance."},
    {"id": "csec", "name": "CSEC", "age": "14-16", "blurb": "CXC Caribbean Secondary Education Certificate, every subject."},
    {"id": "cape", "name": "CAPE", "age": "16-18", "blurb": "CXC Caribbean Advanced Proficiency Examination, Units 1 and 2."},
    {"id": "uni", "name": "UWI & UTech", "age": "18+", "blurb": "University STEM majors at UWI (Mona, St Augustine, Cave Hill, Five Islands) and UTech."},
]

SUBJECTS = {
    "basic": ["Literacy", "Numeracy", "Science Explorations", "Social Skills"],
    "primary": ["Mathematics", "Language Arts", "Science", "Social Studies", "PEP Ability", "SEA Creative Writing"],
    "csec": ["Mathematics", "Additional Mathematics", "English A", "English B", "Biology", "Chemistry", "Physics",
             "Integrated Science", "Human and Social Biology", "Agricultural Science", "Information Technology",
             "Principles of Accounts", "Principles of Business", "Economics", "Office Administration",
             "Social Studies", "Caribbean History", "Geography", "Spanish", "French", "Electronic Document Preparation and Management",
             "Technical Drawing", "Physical Education and Sport", "Visual Arts", "Music", "Theatre Arts",
             "Food and Nutrition", "Religious Education"],
    "cape": ["Pure Mathematics", "Applied Mathematics", "Integrated Mathematics", "Physics", "Chemistry", "Biology",
             "Computer Science", "Information Technology", "Environmental Science", "Economics", "Accounting",
             "Management of Business", "Sociology", "Caribbean Studies", "Communication Studies", "Law",
             "Geography", "History", "Literatures in English", "Spanish", "French", "Digital Media", "Physical Education and Sport"],
    "uni": ["Computer Science (UWI)", "Software Engineering (UWI)", "Electrical and Computer Engineering (UWI)",
            "Mathematics (UWI)", "Physics (UWI)", "Chemistry (UWI)", "Biology / Life Sciences (UWI)",
            "Actuarial Science (UWI)", "Electronics (UWI)", "Computing (UTech)", "Engineering (UTech)",
            "Mathematics and Statistics (UTech)", "Medical Technology (UTech)"],
}

# The CSEC Mathematics syllabus sections (CXC), used for topic tags and the first full subject.
CSEC_MATHS_TOPICS = ["Computation", "Number Theory", "Consumer Arithmetic", "Sets", "Measurement", "Statistics",
                     "Algebra", "Relations, Functions and Graphs", "Geometry and Trigonometry", "Vectors and Matrices"]

# Original practice questions written for CED (generated: true). Real past-paper text is added by the pipeline.
GENERATED = [
    ("Consumer Arithmetic", "A phone costs $48 000 cash, or a deposit of $9 600 plus 12 monthly payments of $3 600. How much more does hire purchase cost? Express it as a percentage of the cash price.", 3, "$9 600 more; 20%"),
    ("Sets", "In a class of 40, 22 take Spanish, 18 take French and 7 take both. Draw a Venn diagram and find how many take neither.", 4, "7"),
    ("Algebra", "Solve the simultaneous equations 2x + 3y = 13 and x - y = -1.", 3, "x = 2, y = 3"),
    ("Algebra", "Factorise completely 6x^2 - 7x - 3.", 2, "(3x + 1)(2x - 3)"),
    ("Relations, Functions and Graphs", "Given f(x) = 3x - 4 and g(x) = x^2, find fg(2) and f^{-1}(x).", 4, "fg(2) = 8; f^{-1}(x) = (x + 4)/3"),
    ("Geometry and Trigonometry", "A ladder 6.5 m long leans against a wall with its foot 2.5 m from the wall. Find the height it reaches and the angle it makes with the ground.", 4, "6 m; 67.4 degrees"),
    ("Statistics", "The marks 12, 15, 15, 18, 20, 21, 25 were scored in a quiz. Find the mean, median and mode.", 3, "mean 18; median 18; mode 15"),
    ("Measurement", "A cylinder has radius 7 cm and height 10 cm. Find its volume, using pi = 22/7.", 2, "1540 cm^3"),
    ("Vectors and Matrices", "Given A = [[2, 1], [5, 3]], find the determinant and the inverse of A.", 3, "det = 1; A^{-1} = [[3, -1], [-5, 2]]"),
    ("Number Theory", "Write 0.000 482 in standard form and 252 as a product of its prime factors.", 2, "4.82 x 10^-4; 2^2 x 3^2 x 7"),
]


def slug(s):
    return "".join(c.lower() if c.isalnum() else "-" for c in s).strip("-").replace("--", "-")


def main():
    items = []
    for level, names in SUBJECTS.items():
        for name in names:
            items.append({"id": f"{level}/{slug(name)}/syllabus", "kind": "syllabus", "level": level, "subject": name,
                          "title": f"{name}: syllabus map", "status": "ready" if (level, name) == ("csec", "Mathematics") else "wanted",
                          "generated": False, "topics": CSEC_MATHS_TOPICS if (level, name) == ("csec", "Mathematics") else []})
    # CSEC Mathematics past-paper slots, 2011-2026 (filled in as the files are processed).
    for year in range(2011, 2027):
        for session in ("May/June", "January"):
            for paper in ("Paper 01", "Paper 02"):
                items.append({"id": f"csec/mathematics/{year}-{slug(session)}-{slug(paper)}", "kind": "past-paper",
                              "level": "csec", "subject": "Mathematics", "year": year, "session": session, "paper": paper,
                              "title": f"CSEC Mathematics {session} {year} {paper}", "status": "wanted", "generated": False})
    # CAPE Pure Mathematics Unit 1 and 2 slots.
    for unit in (1, 2):
        for year in range(2011, 2027):
            items.append({"id": f"cape/pure-mathematics/u{unit}-{year}", "kind": "past-paper", "level": "cape",
                          "subject": "Pure Mathematics", "unit": unit, "year": year, "session": "May/June", "paper": "Paper 02",
                          "title": f"CAPE Pure Mathematics Unit {unit} {year} Paper 02", "status": "wanted", "generated": False})
    # Generated: practice questions and a topical pack.
    qs = []
    for i, (topic, text, marks, answer) in enumerate(GENERATED, 1):
        q = {"id": f"csec/mathematics/gen-q{i:02d}", "kind": "question", "level": "csec", "subject": "Mathematics",
             "topic": topic, "title": f"Practice: {topic}", "text": text, "marks": marks, "answer": answer,
             "status": "ready", "generated": True, "made_from": "CSEC Mathematics syllabus section: " + topic}
        qs.append(q)
    items += qs
    items.append({"id": "csec/mathematics/gen-mock-1", "kind": "generated-paper", "level": "csec", "subject": "Mathematics",
                  "title": "CSEC Mathematics practice paper 1 (generated)", "status": "ready", "generated": True,
                  "questions": [q["id"] for q in qs], "made_from": "CED practice questions across all syllabus sections"})
    out = {"version": 1, "levels": LEVELS, "subjects": SUBJECTS, "items": items}
    (ROOT / "data" / "catalog.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(len(items), "items")


if __name__ == "__main__":
    main()
