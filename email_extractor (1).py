# ============================================================
#  TASK 3 — Task Automation with Python Scripts
#  CodeAlpha Python Programming Internship
#  Script 2: Extract all email addresses from a .txt file
#  Author  : Saurabh Singh Tanwar
#  Date    : June 2025
# ============================================================

# re module — Regular Expression library
# Used to search for patterns inside text
# (e.g. finding all email addresses in a large block of text)
import re

# os module — Operating System interface
# Used here to check whether a file exists before reading it
import os


# ============================================================
# FUNCTION 1 — Create a sample .txt file for testing
# ============================================================
def create_sample_file(filename):
    """
    Generate a sample .txt file containing mixed text and email addresses.
    This is only for demonstration purposes.
    In real usage, the user would provide their own .txt file.
    """

    sample_text = """
    Welcome to the Email Extractor — CodeAlpha Task 3

    Below are some contact details from various sources:

    Student Contact: saurabh.tanwar@ggv.ac.in
    Personal Email : saurabh123@gmail.com

    Faculty Details:
    Professor Sharma  : sharma.professor@ggv.ac.in
    Head of Department: hod.cs@ggv.ac.in
    Admin Office      : admin@university.edu

    CodeAlpha Internship Contacts:
    Official Email : services@codealpha.tech
    Support Email  : services.codealpha@gmail.com

    Other valid emails in this document:
    contact.info@company.org
    test_user123@yahoo.co.in
    developer.name@outlook.com

    The following are NOT valid email addresses (should be ignored):
    notanemail
    @missingusername.com
    missingdomain@
    hello@.com
    just some random text here
    """

    # Open the file in write mode ("w") and write the sample content
    # "w" creates the file if it doesn't exist,
    # or overwrites it if it already does
    with open(filename, "w") as file:
        file.write(sample_text)

    print(f"   ✅ Sample file created: '{filename}'")


# ============================================================
# FUNCTION 2 — Extract all email addresses from a file
# ============================================================
def extract_emails(source_file):
    """
    Read a .txt file and extract all valid email addresses using
    Regular Expressions (re module).

    Parameters:
        source_file (str): Path to the .txt file to scan

    Returns:
        list: A list of unique email addresses found in the file
    """

    # ── Email Pattern Explained ──────────────────────────────
    #
    # A valid email looks like: username@domain.extension
    # Example: saurabh123@gmail.com
    #
    # Pattern breakdown:
    #
    # [a-zA-Z0-9._%+-]+
    #   → One or more characters that can be:
    #     a-z (lowercase letters)
    #     A-Z (uppercase letters)
    #     0-9 (digits)
    #     . _ % + - (special characters allowed in email usernames)
    #
    # @
    #   → Exactly one @ symbol (required in every email)
    #
    # [a-zA-Z0-9.-]+
    #   → One or more characters for the domain name
    #     (e.g. "gmail", "ggv", "codealpha")
    #
    # \.
    #   → A literal dot (.)
    #     In regex, plain "." means "any character"
    #     So we use "\." to mean "an actual dot only"
    #
    # [a-zA-Z]{2,}
    #   → Two or more letters for the extension
    #     (e.g. "com", "in", "edu", "org", "tech")
    #     {2,} means "at least 2 characters"
    #
    # Full pattern matches: saurabh123@gmail.com ✅
    # Does NOT match     : @missing.com          ❌
    # Does NOT match     : notanemail            ❌

    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    # ── Validate that the source file exists ─────────────────
    if not os.path.exists(source_file):
        print(f"\n   ❌ File not found: '{source_file}'")
        print("   Please check the filename and try again.")
        return []   # Return an empty list — nothing to extract

    # ── Read the entire file content ─────────────────────────
    # "r" = read mode — we only want to read, not write
    with open(source_file, "r") as file:
        content = file.read()   # Read all text at once into 'content'

    print(f"\n   ✅ File read successfully: '{source_file}'")
    print(f"   Total characters scanned: {len(content)}")

    # ── Find all matching email addresses ────────────────────
    # re.findall() scans the entire text and returns ALL matches
    # as a Python list
    #
    # Example:
    # re.findall(pattern, "contact me at abc@gmail.com or xyz@yahoo.in")
    # → ["abc@gmail.com", "xyz@yahoo.in"]

    found_emails = re.findall(email_pattern, content)

    # ── Remove duplicate email addresses ─────────────────────
    # set() automatically removes duplicates
    # (if the same email appears 3 times, it's stored only once)
    # list() converts it back to a list for ordered display
    unique_emails = list(set(found_emails))

    return unique_emails


# ============================================================
# FUNCTION 3 — Save extracted emails to an output file
# ============================================================
def save_emails(emails, output_file):
    """
    Write all extracted email addresses to a new .txt file.

    Parameters:
        emails      (list): List of email addresses to save
        output_file (str) : Name of the output file to create
    """

    # Open file in write mode ("w")
    # This creates a new file or overwrites an existing one
    with open(output_file, "w") as file:

        # Write a formatted header
        file.write("=" * 45 + "\n")
        file.write("   EXTRACTED EMAIL ADDRESSES\n")
        file.write("   CodeAlpha Task 3 — Email Extractor\n")
        file.write("   Author: Saurabh Singh Tanwar\n")
        file.write("=" * 45 + "\n\n")

        file.write(f"Total emails found: {len(emails)}\n\n")

        # Write each email on a separate numbered line
        # enumerate() provides an index alongside each item
        # start=1 makes the numbering begin at 1 (not 0)
        for i, email in enumerate(emails, start=1):
            file.write(f"{i}. {email}\n")

        file.write("\n" + "=" * 45 + "\n")

    print(f"\n   ✅ Emails saved to: '{output_file}'")


# ============================================================
# FUNCTION 4 — Display results on the screen
# ============================================================
def display_results(emails):
    """
    Print all extracted email addresses to the console
    in a clean, numbered format.

    Parameters:
        emails (list): List of extracted email addresses
    """

    print("\n" + "=" * 45)
    print("   📧  EXTRACTED EMAILS")
    print("=" * 45)

    if len(emails) == 0:
        print("\n   ❌ No email addresses found in the file.")
        print("   Make sure your file contains valid emails.")
    else:
        print(f"\n   Total emails found: {len(emails)}\n")

        # Print each email with a serial number
        for i, email in enumerate(emails, start=1):
            print(f"   {i}. {email}")

    print("\n" + "=" * 45)


# ============================================================
# MAIN FUNCTION
# ============================================================
def main():
    """
    Main function — coordinates all steps:
    1. Ask user for source file name
    2. Create a sample file if none provided
    3. Extract emails using regex
    4. Display results on screen
    5. Save results to an output file
    """

    print("\n" + "=" * 45)
    print("   📧  EMAIL EXTRACTOR")
    print("   CodeAlpha Task 3 — Script 2")
    print("   Author: Saurabh Singh Tanwar")
    print("=" * 45)

    # ── Step 1: Get source file name from user ───────────────
    print("\n📄 Enter the name of your .txt file:")
    print("   (Press Enter to use a generated sample file)\n")

    source_file = input("   File name: ").strip()

    # If user pressed Enter without typing, create a sample file
    if source_file == "":
        source_file = "sample_emails.txt"
        print(f"\n   No file provided — creating sample file...")
        create_sample_file(source_file)

    # ── Step 2: Define the output file name ──────────────────
    output_file = "extracted_emails.txt"

    # ── Step 3: Extract emails from the file ─────────────────
    print(f"\n🔍 Scanning '{source_file}' for email addresses...")
    emails = extract_emails(source_file)

    # ── Step 4: Display results on screen ────────────────────
    display_results(emails)

    # ── Step 5: Save results to output file ──────────────────
    if len(emails) > 0:
        save_emails(emails, output_file)
        print(f"\n   💾 Open '{output_file}' to see your results!\n")
    else:
        print("\n   ⚠️  Nothing to save — no emails were found.\n")


# ============================================================
# Entry Point
# Ensures main() only runs when this file is executed directly
# ============================================================
if __name__ == "__main__":
    main()
