import re
import os

# Step 1: Define file paths
input_file = 'input.txt'
output_file = 'emails.txt'

# Step 2: Define a regex pattern to extract emails
email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'

# Step 3: Read the input file and extract emails
with open(input_file, 'r') as file:
    content = file.read()
    emails = re.findall(email_pattern, content)

# Step 4: Remove duplicates (optional)
unique_emails = sorted(set(emails))

# Step 5: Write the extracted emails to a new file
with open(output_file, 'w') as file:
    for email in unique_emails:
        file.write(email + '\n')

print(f"✅ Extracted {len(unique_emails)} unique email(s) to '{output_file}'")
