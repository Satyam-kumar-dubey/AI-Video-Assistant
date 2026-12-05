
from dotenv import load_dotenv

load_dotenv()

from utils.audio_processor import process_input
from core.transcriber import transcribe_all
from core.summarizer import summarize, generate_title
from core.extractor import (
    extract_action_items,
    extract_key_decisions,
    extract_questions
)


def main():

    source = "https://www.youtube.com/watch?v=_Q-e_nczWqM&t=223s"
    language = "english"

    try:
        # Step 1: Extract and process audio
        chunks = process_input(source)

        # Step 2: Transcribe audio
        transcript = transcribe_all(chunks, language=language)

        if not transcript.strip():
            raise ValueError("No transcript was generated.")

        print("\n" + "=" * 60)
        print("TRANSCRIPT")
        print("=" * 60)
        print(transcript[:500] + "..." if len(transcript) > 500 else transcript)

        # Step 3: Generate title
        print("\nGenerating title...")
        title = generate_title(transcript)

        # Step 4: Generate summary
        print("Generating summary...")
        summary = summarize(transcript)

        # Step 5: Extract meeting information
        print("Extracting action items...")
        action_items = extract_action_items(transcript)

        print("Extracting key decisions...")
        decisions = extract_key_decisions(transcript)

        print("Extracting open questions...")
        questions = extract_questions(transcript)

        # Step 6: Display results
        print("\n" + "=" * 60)
        print(f"TITLE: {title}")
        print("=" * 60)

        print("\nSUMMARY")
        print("-" * 60)
        print(summary)

        print("\nACTION ITEMS")
        print("=" * 60)
        print(action_items)

        print("\nKEY DECISIONS")
        print("=" * 60)
        print(decisions)

        print("\nOPEN QUESTIONS")
        print("=" * 60)
        print(questions)

        print("\nProcessing completed successfully!")

    except Exception as e:
        print(f"\nError while processing video: {e}")
        raise


if __name__ == "__main__":
    main()
