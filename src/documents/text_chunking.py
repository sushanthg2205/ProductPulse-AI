
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = PROJECT_ROOT / "data" / "extracted"
OUTPUT_DIR = PROJECT_ROOT / "data" / "chunks"


def create_chunks(text, chunk_size=300, overlap=50):

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap value")

    words = text.split()

    chunks = []
    current_words = []
    current_length = 0

    for word in words:

        added_length = len(word) + (
            1 if current_words else 0
        )

        if current_words and current_length + added_length > chunk_size:

            chunks.append(" ".join(current_words))

            # Keep words from the end for overlap
            overlap_words = []
            overlap_length = 0

            for previous_word in reversed(current_words):

                word_length = len(previous_word) + (
                    1 if overlap_words else 0
                )

                if overlap_length + word_length > overlap:
                    break

                overlap_words.insert(0, previous_word)
                overlap_length += word_length

            current_words = overlap_words
            current_length = overlap_length

        current_words.append(word)

        if len(current_words) == 1:
            current_length = len(word)
        else:
            current_length += len(word) + 1

    if current_words:
        chunks.append(" ".join(current_words))

    return chunks


def process_manual():

    print("Starting improved document chunking...")

    input_file = (
        INPUT_DIR / "samsung_galaxy_s24_extracted.txt"
    )

    text = input_file.read_text(encoding="utf-8")

    chunks = create_chunks(
        text,
        chunk_size=300,
        overlap=50
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Remove previous chunk files
    for old_file in OUTPUT_DIR.glob("chunk_*.txt"):
        old_file.unlink()

    for index, chunk in enumerate(chunks, start=1):

        output_file = OUTPUT_DIR / f"chunk_{index}.txt"

        output_file.write_text(
            chunk,
            encoding="utf-8"
        )

    print("\nImproved chunking completed!")
    print("Total words:", len(text.split()))
    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):
        print(f"Chunk {index}: {len(chunk)} characters")

    print("Saved to:", OUTPUT_DIR)


if __name__ == "__main__":
    process_manual()

