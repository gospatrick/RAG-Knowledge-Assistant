
import re

from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_document(text: str, metadata: dict) -> list:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    document_id = metadata["document_id"]
    chunks = []
    chunk_index = 0

    def add_chunks(section_text, week, topic):
        nonlocal chunk_index

        for part in splitter.split_text(section_text.strip()):
            if not part.strip():
                continue

            chunks.append({
                "chunk_id": f"{document_id}_chunk_{chunk_index}",
                "text": f"{week}\n{topic}\n{part}",
                "metadata": {
                    **metadata,
                    "week": week,
                    "topic": topic
                }
            })

            chunk_index += 1

    week_pattern = re.compile(
        r"(?im)^\s*(Week\s+\d+)\s*$"
    )

    week_matches = list(week_pattern.finditer(text))

    # Handle ordinary documents without weekly headings.
    if not week_matches:
        add_chunks(text, "General", "General")
        return chunks

    # Process introductory content.
    introduction = text[:week_matches[0].start()].strip()

    if introduction:
        add_chunks(
            introduction,
            "General",
            "Introduction"
        )

    # Process weekly sections.
    for index, match in enumerate(week_matches):

        week = match.group(1).strip()

        section_start = match.end()
        section_end = (
            week_matches[index + 1].start()
            if index + 1 < len(week_matches)
            else len(text)
        )

        section_text = text[section_start:section_end].strip()

        lines = section_text.splitlines()
        current_topic = "General"
        topic_lines = []

        def flush_topic():
            if topic_lines:
                add_chunks(
                    "\n".join(topic_lines),
                    week,
                    current_topic
                )

        for line in lines:

            stripped = line.strip()

            is_heading = (
                stripped
                and len(stripped) < 100
                and not stripped.endswith((".", ",", ";", ":"))
                and not stripped.lower().startswith(
                    ("i ", "we ", "the ", "this ", "during ", "for ")
                )
            )

            if is_heading:
                flush_topic()
                current_topic = stripped
                topic_lines = []
            else:
                topic_lines.append(line)

        flush_topic()

    return chunks
