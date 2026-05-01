import cv2
import pytesseract
import re
from datetime import datetime

# 🔴 Tesseract path (keep ONLY if needed on your system)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


# --------------------------------------------------
# PREPROCESSING FUNCTION
# --------------------------------------------------
def preprocess(img):
    # Resize for better OCR accuracy
    img = cv2.resize(
        img,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Balanced contrast enhancement
    gray = cv2.convertScaleAbs(
        gray,
        alpha=1.3,
        beta=0
    )

    # Mild blur to reduce noise
    gray = cv2.GaussianBlur(
        gray,
        (3, 3),
        0
    )

    return gray


# --------------------------------------------------
# EXTRACTION FUNCTION
# --------------------------------------------------
def extract_details(text, file):

    data = {
        "File": file,
        "Name": "",
        "Father Name": "",
        "DOB": "",
        "DL Number": "",
        "Issue Date": "",
        "Valid Till": "",
        "Address": "",
        "Licence Status": "",
        "Expiry Status": ""
    }

    # Clean OCR text
    text = text.replace("\n", " ")
    clean = text.upper()

    # --------------------------------------------------
    # DL NUMBER
    # --------------------------------------------------
    dl_match = re.search(
        r'[A-Z]{2}\s?-?\d{2}\s?\d{4,10}',
        clean
    )

    if dl_match:
        data["DL Number"] = dl_match.group().strip()

    # --------------------------------------------------
    # NAME (Improved)
    # --------------------------------------------------
    invalid_words = [
        "TRANSPORT",
        "GOVERNMENT",
        "INDIA",
        "DRIVING",
        "LICENCE",
        "LICENSE",
        "AUTHORITY",
        "CARD",
        "DEPARTMENT"
    ]

    name = ""

    name_match = re.search(
        r'NAME\s*[:\-]?\s*([A-Z ]{3,})',
        clean
    )

    if name_match:
        temp = name_match.group(1)

        # Stop extraction at next known fields
        temp = re.split(
            r'DOB|S/W/D|ADDRESS|ISSUE|VALID|DL|BG',
            temp
        )[0]

        temp = re.sub(r'\s+', ' ', temp).strip()

        if not any(word in temp for word in invalid_words):
            words = temp.split()

            # Keep max 3 words only
            if len(words) > 3:
                words = words[:3]

            # Remove last single garbage letter
            if len(words) > 0 and len(words[-1]) == 1:
                words = words[:-1]

            name = " ".join(words)

    # Fallback logic
    if not name:
        words = clean.split()

        for i, word in enumerate(words):
            if word == "NAME" and i + 1 < len(words):
                possible_name = " ".join(words[i + 1:i + 4])

                if not any(w in possible_name for w in invalid_words):
                    name = possible_name.strip()
                    break

    data["Name"] = name

    # --------------------------------------------------
    # FATHER NAME
    # --------------------------------------------------
    father_match = re.search(
        r'(S/W/D|S W D)[:\s]+([A-Z ]+)',
        clean
    )

    if father_match:
        fname = father_match.group(2)

        fname = re.split(
            r'DOB|BG|ADDRESS|ISSUE|VALID',
            fname
        )[0]

        fname = re.sub(r'\s+', ' ', fname).strip()

        words = fname.split()

        if len(words) > 2 and len(words[-1]) == 1:
            words = words[:-1]

        data["Father Name"] = " ".join(words[:3])

    # --------------------------------------------------
    # DOB
    # --------------------------------------------------
    dob_match = re.search(
        r'\d{2}/\d{2}/\d{2,4}',
        clean
    )

    if dob_match:
        data["DOB"] = dob_match.group()

    # --------------------------------------------------
    # ISSUE DATE
    # --------------------------------------------------
    issue_match = re.search(
        r'ISSUE DATE[:\s]*(\d{2}/\d{2}/\d{4})',
        clean
    )

    if issue_match:
        data["Issue Date"] = issue_match.group(1)

    # --------------------------------------------------
    # VALID TILL
    # --------------------------------------------------
    valid_match = re.search(
        r'VALIDITY[:\s]*(\d{2}/\d{2}/\d{4})',
        clean
    )

    if valid_match:
        data["Valid Till"] = valid_match.group(1)

    # --------------------------------------------------
    # LICENCE VALIDITY CHECK
    # --------------------------------------------------
    if data["Valid Till"]:
        try:
            valid_date = datetime.strptime(
                data["Valid Till"],
                "%d/%m/%Y"
            )

            today = datetime.today()

            if valid_date >= today:
                data["Expiry Status"] = "Active"
                data["Licence Status"] = "Valid Licence"
            else:
                data["Expiry Status"] = "Expired"
                data["Licence Status"] = "Invalid Licence"

        except:
            data["Expiry Status"] = "Date Format Error"
            data["Licence Status"] = "Verification Failed"

    # Extra validation if DL Number missing
    if not data["DL Number"]:
        data["Licence Status"] = "Invalid Licence"

    # --------------------------------------------------
    # ADDRESS (Improved)
    # --------------------------------------------------
    address_match = re.search(
        r'ADDRESS[:\s]*(.+?)(ISSUE DATE|VALIDITY|AUTHORISATION|SIGNATURE|DL|DOB)',
        clean
    )

    if address_match:
        address = address_match.group(1)

        # Remove unwanted symbols
        address = re.sub(
            r'[^A-Z0-9 ,\-]',
            '',
            address
        )

        # Remove extra spaces
        address = re.sub(
            r'\s+',
            ' ',
            address
        )

        data["Address"] = address.strip()

    return data


# --------------------------------------------------
# MAIN FUNCTION
# --------------------------------------------------
def process_image(file_path, filename):

    img = cv2.imread(file_path)

    # Always return consistent structure
    if img is None:
        return {
            "File": filename,
            "Name": "",
            "Father Name": "",
            "DOB": "",
            "DL Number": "",
            "Issue Date": "",
            "Valid Till": "",
            "Address": "",
            "Licence Status": "",
            "Expiry Status": "",
            "Error": "Invalid image"
        }

    # Preprocess image
    processed = preprocess(img)

    # OCR extraction
    text = pytesseract.image_to_string(
        processed,
        config='--oem 3 --psm 4'
    )

    # Optional debug
    # print("OCR TEXT:\n", text)

    # Extract structured details
    data = extract_details(
        text,
        filename
    )

    return data