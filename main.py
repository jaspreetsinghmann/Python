#Libraries used Major :PyPDF2 (does the task of dealing with PDF's)
import os
import re
import dateparser
from PyPDF2 import PdfReader

#We can make it static as well as Dynamic
FOLDER_PATH = input("Enter your folder path: ")  


def extract_text_from_pdf(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        text = ''
        for page in reader.pages:
            text += page.extract_text() or ''
        return text
    except Exception as e:
        print(f"Error extracting from {pdf_path}: {e}")
        return ''

#Main DATE Checker Logic
def find_date_in_text(text):
    #Basic regex 
    date_pattern = re.compile(
        r'(?:\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b|' #Handles in digits format 
        r'(?:\b\d{1,2}\s)?(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|'
        r'May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|'
        r'Nov(?:ember)?|Dec(?:ember)?)(?:\s\d{1,2})?(?:,?\s\d{2,4})?\b)', #Handles in alphabets
        re.IGNORECASE
    )

    matches = date_pattern.findall(text)
    if not matches: return None
    for match in matches:
        parsed_date = dateparser.parse(match, settings={'DATE_ORDER': 'DMY'})
        if parsed_date: return parsed_date
    return None

def rename_pdfs_with_date(folder_path):
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.pdf'):
            file_path = os.path.join(folder_path, filename)
            text = extract_text_from_pdf(file_path)
            found_date = find_date_in_text(text)

            if found_date:
                new_name = f"{found_date.day}_{found_date.strftime('%B')}.pdf"
                new_path = os.path.join(folder_path, new_name)

                counter = 1
                while os.path.exists(new_path):
                    new_name = f"{found_date.day}_{found_date.strftime('%B')}_{counter}.pdf"
                    new_path = os.path.join(folder_path, new_name)
                    counter += 1

                os.rename(file_path, new_path)
                print(f"Renamed: {filename} → {new_name}")
            else:
                print(f"No date found in: {filename}")

if __name__ == '__main__':
    if os.path.exists(FOLDER_PATH):
        rename_pdfs_with_date(FOLDER_PATH)
    else:
        print(f"Invalid folder path: {FOLDER_PATH}")
