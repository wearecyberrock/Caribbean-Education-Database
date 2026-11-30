---
name: ced-contribute
description: Format new material as CED data and send it as a pull request.
version: 1.0.0
author: Agentsar (wearecyberrock)
license: MIT
---

# CED Contribute

Turns a past paper, mark scheme, syllabus or notes into Caribbean Education Database data and sends it back.

## Procedure
1. **Text:** take the text from the PDF if it has real text; for scans use OCR, and a vision model for maths
   (write it as LaTeX) and diagrams (crop them as images).
2. **Split** into questions and parts, with marks. Check the marks add up to the paper total.
3. **Tag** each question with its syllabus `topic`.
4. **Write** `paper.json` and `paper.md` following SCHEMA.md, under `ced/<level>/<subject>/papers/`.
5. **Record** where it came from (`source`) and whether it is `generated`.
6. Open a pull request on https://github.com/wearecyberrock/Caribbean-Education-Database (fork, branch, commit, PR),
   or send the files to the maintainers. Never include anyone's password, student ID or personal grades.
