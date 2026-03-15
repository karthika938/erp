# routes/upload_tools.py

from flask import Blueprint, request, jsonify, send_file
import pandas as pd
from io import BytesIO
from services import mapping_service as svc  # adjust if using other services

upload_tools_bp = Blueprint("upload_tools", __name__)

ALLOWED_EXTENSIONS = {"xls", "xlsx"}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@upload_tools_bp.route("/upload/tools", methods=["POST"])
def upload_tools():
    file = request.files.get("file")
    if not file or not allowed_file(file.filename):
        return jsonify({"error": "Invalid or missing file"}), 400

    sheet = request.form.get("sheet") or 0
    header = int(request.form.get("header", 0))

    try:
        # ✅ Read Excel file directly from memory
        df = pd.read_excel(file, sheet_name=sheet, header=header)
        
        # Example: if you have a service function to process the tools file
        processed_df = svc.process_tools_file(df)

        # ✅ Write processed file into memory
        output = BytesIO()
        processed_df.to_excel(output, index=False)
        output.seek(0)

        return send_file(output,
                         as_attachment=True,
                         download_name="processed_tools.xlsx",
                         mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    except Exception as e:
        return jsonify({"error": str(e)}), 500
