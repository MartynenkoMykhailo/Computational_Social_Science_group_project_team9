import sys
import os
import csv
import subprocess
import glob



# Set this to the directory containing your input .zst Reddit comment files
INPUT_DIR = r"path\to\your\reddit_comments_dir"
# Set this to the main directory where all output files will be saved
OUTPUT_DIR = r"path\to\your\output_dir"

# This directory will be created inside OUTPUT_DIR to store the final filtered CSVs
SECOND_FILTER_OUTPUT_DIR = os.path.join(OUTPUT_DIR, "authors_filtered")
UNIQUE_AUTHORS_FILE = os.path.join(OUTPUT_DIR, "unique_authors.txt")


os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(SECOND_FILTER_OUTPUT_DIR, exist_ok=True)


def run_filter_subreddit():
    """Step 1: Filter posts from subreddit 'politics'"""
    print("Step 1: Filtering subreddit 'politics' ...")
    subprocess.run(
        [
            sys.executable,
            "reddit_zst_filter.py",
            INPUT_DIR,
            "--field",
            "subreddit",
            "--value",
            "politics"
        ],
        check=True
    )

    print(f"Subreddit filter complete. Check for new CSVs in {OUTPUT_DIR}")


def extract_unique_authors():
    """Step 2: Extract all unique authors (excluding [deleted])"""
    print("Step 2: Extracting unique authors...")

    author_set = set()

    #Find all .csv files in the main output directory
    search_pattern = os.path.join(OUTPUT_DIR, "*.csv")
    csv_files = glob.glob(search_pattern)

    if not csv_files:
        print(f"WARNING: No .csv files found in {OUTPUT_DIR}")
        print("   Step 2 skipped. unique_authors.txt will be empty.")
        with open(UNIQUE_AUTHORS_FILE, "w", encoding="utf-8") as f:
            pass
        print(f"Created empty file → {UNIQUE_AUTHORS_FILE}")
        return

    print(f"   Found {len(csv_files)} CSV files to process...")
    total_comments_processed = 0


    for csv_file in csv_files:

        csv_dir = os.path.dirname(csv_file)

        if os.path.normpath(csv_dir) == os.path.normpath(SECOND_FILTER_OUTPUT_DIR):
            print(f"   ... skipping file in authors_filtered dir: {os.path.basename(csv_file)}")
            continue

        print(f"   ... processing file: {os.path.basename(csv_file)}")
        try:
            with open(csv_file, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    author = row.get("author")
                    if author and author.strip().lower() != "[deleted]":
                        author_set.add(author.strip())
                        total_comments_processed += 1
        except Exception as e:
            print(f"   Error while reading {csv_file}: {e}")
            print(f"   The file might be empty or corrupted. Skipping it.")

    print(f"   ... Processed {total_comments_processed:,} comments from {len(author_set):,} unique authors.")


    print(f"   ... Saving all unique authors.")

    all_unique_authors = list(author_set)
    all_unique_authors.sort()

    with open(UNIQUE_AUTHORS_FILE, "w", encoding="utf-8") as f:
        for a in all_unique_authors:
            f.write(a + "\n")

    print(f"Found {len(all_unique_authors):,} unique authors → {UNIQUE_AUTHORS_FILE}")


def run_filter_authors():
    """Step 3: Filter posts by the authors we extracted"""
    print("Step 3: Filtering posts by selected authors ...")


    if not os.path.exists(UNIQUE_AUTHORS_FILE) or os.path.getsize(UNIQUE_AUTHORS_FILE) == 0:
        print("   Skipping author filter: unique_authors.txt is empty.")
        return

    subprocess.run(
        [
            sys.executable,
            "reddit_zst_filter.py",
            INPUT_DIR,
            "--field",
            "author",
            "--values-file",
            UNIQUE_AUTHORS_FILE

        ],
        check=True
    )

    print(f"Author filter complete → files in {SECOND_FILTER_OUTPUT_DIR}")


def main():
    print("Starting Reddit political dataset pipeline...\n")

    run_filter_subreddit()
    extract_unique_authors()
    run_filter_authors()

    print("\nPipeline finished successfully!")


if __name__ == "__main__":
    main()
