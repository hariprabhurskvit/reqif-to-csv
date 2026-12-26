# reqif-to-csv

Converts a ReqIF file to a CSV that req-quality-checker can read.

## Output
- Columns, in this order: id,level,text,parent_id,asil
- A missing attribute becomes an empty cell. Never guess or invent a value.

## Commands
- Activate the environment: source .venv/bin/activate
- Run the tests: python3 -m pytest -q

## Rules
- Use the `reqif` library for parsing. Do not write an XML parser.
- Write a failing test first, then the code.
- Keep functions small, with type hints and a one-line docstring.
- Use synthetic requirements only. No customer or employer data.
- Ask before adding a dependency.
- Do not commit or push. I review the diff and commit myself.

## Out of scope for v0.1
- ReqIF export, GUI, tool-specific variants (DOORS, Polarion, ...)
