import os
import argparse

def generate_passwords(student_id):
    passwords = set()
    sid = str(student_id)
    
    # Common prefixes, suffixes, symbols, and years for password generation
    prefixes = ["", "admin", "user", "pass", "test", "root", "login", "sec", "my", "portal"]
    suffixes = ["", "123", "!", "1234", "2023", "2024", "2025", "2026", "#", "@", "pwd", "01"]
    symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "_", "-"]
    years = ["2020", "2021", "2022", "2023", "2024", "2025", "2026"]
    
    # Leet speak variation
    leet_sid = sid.replace('o', '0').replace('e', '3').replace('i', '1').replace('a', '4').replace('s', '$')

    # Add baseline forms
    passwords.add(sid)
    passwords.add(leet_sid)
    passwords.add(sid.capitalize())

    # Generate combination variations
    for p in prefixes:
        for s in suffixes:
            passwords.add(f"{p}{sid}{s}")
            passwords.add(f"{p}{leet_sid}{s}")

    for sym in symbols:
        passwords.add(f"{sid}{sym}")
        passwords.add(f"{sym}{sid}{sym}")
        passwords.add(f"{leet_sid}{sym}")
        passwords.add(f"{sym}{sid}")

    for y in years:
        passwords.add(f"{sid}{y}")
        passwords.add(f"{y}{sid}")
        passwords.add(f"{sid}_{y}")

    # Extra structural variants (reversal, doubling)
    passwords.add(sid[::-1])
    passwords.add(sid * 2)

    # If we need more to strictly reach 300 unique passwords, append deterministic counters
    counter = 0
    while len(passwords) < 300:
        passwords.add(f"{sid}_{counter}")
        counter += 1

    # Slice strictly to 300 unique items
    return list(passwords)[:300]

def main():
    parser = argparse.ArgumentParser(description="Deterministic Wordlist Generator for Lab Assignment")
    parser.add_argument("--id", required=True, help="Student ID")
    parser.add_argument("--out", required=True, help="Output directory path")
    args = parser.parse_args()

    # Ensure the output directory exists
    os.makedirs(args.out, exist_ok=True)
    
    passwords = generate_passwords(args.id)
    
    # Construct filename based on assignment specifications: wordlist_<student_id>.txt
    filename = os.path.join(args.out, f"wordlist_{args.id}.txt")
    
    with open(filename, "w") as f:
        for pwd in passwords:
            f.write(f"{pwd}\n")

    print(f"Written {len(passwords)} passwords to {filename}")

if __name__ == "__main__":
    main()