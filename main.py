from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import shutil
import os
import pandas as pd
import uuid

from ocr_utils import process_image

app = FastAPI(
    title="Driving Licence OCR System",
    description="Driving Licence Information Extraction and Verification using OCR",
    version="1.0"
)

# --------------------------------------------------
# CORS Configuration
# --------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# Folder Setup
# --------------------------------------------------
TEMP_FOLDER = "temp"
OUTPUT_FOLDER = "output"
EXCEL_PATH = os.path.join(OUTPUT_FOLDER, "output.xlsx")

os.makedirs(TEMP_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# --------------------------------------------------
# Default Response Structure
# --------------------------------------------------
def default_structure(filename=""):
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
        "Error": ""
    }


# --------------------------------------------------
# Save Data to Excel
# --------------------------------------------------
def save_to_excel(data):
    df = pd.DataFrame([data])

    try:
        if not os.path.exists(EXCEL_PATH):
            df.to_excel(EXCEL_PATH, index=False)

        else:
            existing_df = pd.read_excel(EXCEL_PATH)

            updated_df = pd.concat(
                [existing_df, df],
                ignore_index=True
            )

            updated_df.to_excel(
                EXCEL_PATH,
                index=False
            )

        return True, ""

    except Exception as e:
        return False, str(e)


# --------------------------------------------------
# Upload Endpoint
# --------------------------------------------------
@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):

    file_path = ""

    try:
        # Generate unique temporary filename
        unique_filename = f"{uuid.uuid4()}_{file.filename}"
        file_path = os.path.join(
            TEMP_FOLDER,
            unique_filename
        )

        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer
            )

        # OCR Processing
        extracted_data = process_image(
            file_path,
            file.filename
        )

        # Ensure complete response structure
        final_data = default_structure(file.filename)
        final_data.update(extracted_data)

        # Save to Excel
        success, error_msg = save_to_excel(final_data)

        if not success:
            final_data["Error"] = f"Excel write failed: {error_msg}"

        # Cleanup temp file
        if os.path.exists(file_path):
            os.remove(file_path)

        return {
            "message": "Driving licence processed successfully",
            "data": final_data
        }

    except Exception as e:
        # Safe cleanup
        if file_path and os.path.exists(file_path):
            os.remove(file_path)

        error_data = default_structure(
            file.filename if file else ""
        )
        error_data["Error"] = str(e)

        return {
            "message": "Processing failed",
            "data": error_data
        }


# --------------------------------------------------
# Download Excel Endpoint
# --------------------------------------------------
@app.get("/download/")
def download_file():

    if not os.path.exists(EXCEL_PATH):
        return {
            "error": "No Excel file found yet."
        }

    return FileResponse(
        path=EXCEL_PATH,
        filename="Driving_Licence_OCR_Output.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# --------------------------------------------------
# Health Check Endpoint
# --------------------------------------------------
@app.get("/")
def home():
    return {
        "message": "Driving Licence OCR API is running successfully"
    }
