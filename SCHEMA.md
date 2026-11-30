# CED data format

Every item is one JSON object (one line in a `.jsonl` export).

| Field | Meaning |
|---|---|
| `id` | `level/subject/name`, unique |
| `kind` | `syllabus`, `past-paper`, `question`, `generated-paper` (VLE skill adds `course`, `deadline`, `grade`, `material`) |
| `level` | `basic`, `primary`, `csec`, `cape`, `uni` |
| `subject` | Subject or major, e.g. `Mathematics`, `Pure Mathematics`, `Computer Science (UWI)` |
| `year`, `session`, `paper`, `unit` | When known. `session`: `May/June` or `January` |
| `topic` / `topics` | Syllabus section(s) |
| `text` | Question text in Markdown; maths in LaTeX (`$x^2$`) |
| `marks`, `answer` | Marks for the question; answer or mark scheme |
| `status` | `ready` (data present) or `wanted` (on the roadmap) |
| `generated` | `true` for material written for CED; then `made_from` says what from |
| `source` | Where it came from (link or reference) |

A full past paper adds `questions: [{number, parts: [{label, text, marks, topic, answer}], figures: []}]` and
`file` (the original PDF). Originals are kept outside git; the JSON is in `ced/` and `data/`.
