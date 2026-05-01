# 🚗 Automated Driving Licence Verification and Data Extraction System using OCR

## 📌 Overview
The **Automated Driving Licence Verification and Data Extraction System** is an OCR-based application designed to extract structured information from driving licence images and automatically verify their validity.

The system eliminates manual data entry and reduces human errors by combining **image processing**, **Optical Character Recognition (OCR)**, and **pattern-based data extraction** techniques.

It is capable of extracting key details such as:
- Name
- Father’s Name
- Date of Birth
- Driving Licence Number
- Issue Date
- Validity Date
- Address

Additionally, the system performs **automatic licence validity verification** by comparing the extracted expiry date with the current system date.

---

## 🚀 Features

- 📤 Upload driving licence image via UI
- 🧠 OCR-based text extraction using Tesseract
- 🧹 Image preprocessing (grayscale, enhancement, noise reduction)
- 🔍 Field extraction using Regular Expressions (Regex)
- ✅ Automatic licence validity check (Valid / Expired)
- 📊 Data storage in Excel format
- ⚡ FastAPI backend for efficient processing
- 🌐 Interactive frontend with preview and drag-drop support

---

## 🛠️ Tech Stack

### Backend
- Python
- FastAPI
- Pandas

### Image Processing & OCR
- OpenCV
- Tesseract OCR
- Pillow

### Frontend
- HTML
- CSS
- JavaScript

### Data Storage
- Excel (.xlsx using openpyxl)

---

## 📂 Project Structure

```

ocr_project/
│
├── main.py              # FastAPI backend
├── ocr_utils.py         # OCR + preprocessing + extraction logic
├── requirements.txt     # Dependencies
├── README.md
├── .gitignore
│
├── temp/                # Temporary uploaded images
├── output/
│   └── output.xlsx      # Extracted data stored here
│
└── frontend/
└── index.html       # User interface

```

---

## ⚙️ System Workflow

```

User Upload → FastAPI → Image Preprocessing → OCR → Regex Extraction
→ Licence Validation → Excel Storage → Display Result

````

---

## ▶️ How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
````

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Install Tesseract OCR

Download and install Tesseract from:
👉 [https://github.com/tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract)

Then set path in `ocr_utils.py` if required:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

---

### Step 4: Run the Backend Server

```bash
uvicorn main:app --reload
```

---

### Step 5: Open Frontend

Open `frontend/index.html` in your browser

OR use API directly:

```
http://127.0.0.1:8000/docs
```

---

## 📸 Output

The system provides:

* Extracted structured data (Name, DOB, DL No., etc.)
* Licence status (Valid / Expired)
* Excel file with stored records

---

## 🧪 Sample Output Fields

| Field       | Description            |
| ----------- | ---------------------- |
| Name        | Licence holder name    |
| Father Name | Parent/guardian name   |
| DOB         | Date of birth          |
| DL Number   | Driving licence number |
| Issue Date  | Date of issue          |
| Valid Till  | Expiry date            |
| Address     | Licence address        |
| Status      | Valid / Expired        |

---

## 📊 Key Highlights

* Improves OCR accuracy using preprocessing techniques
* Handles noisy and real-world images
* Modular code structure (separation of backend and OCR logic)
* Practical implementation with Excel integration
* Real-world application in verification systems

---

## ⚠️ Limitations

* Works best on printed licences (not handwritten)
* Accuracy depends on image quality
* Regex patterns may vary for different licence formats
* Requires proper Tesseract configuration

---

## 🔮 Future Scope

* Handwritten text recognition
* Multi-language OCR support
* Mobile application development
* Cloud deployment (AWS / Azure)
* Integration with government APIs
* Face matching for identity verification

---

## 👨‍💻 Author

**Rimi Singh**
B.Tech – Computer Science & Engineering
Medi-Caps University

---