import os
import uuid

import cv2
import numpy as np
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

from algorithm import process_all_algorithms
from metric import calculate_metrics

app = Flask(__name__)

CORS(app, origins=[
    "http://localhost:5173",
    "https://906sabari.github.io"
])

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp", "bmp", "tif", "tiff"}

# retinex with sigma 250 is really slow on big images, so resize first
# set to None if you want full resolution
MAX_SIDE = 800

app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def resize_if_needed(image):
    if not MAX_SIDE:
        return image

    h, w = image.shape[:2]
    scale = MAX_SIDE / max(h, w)
    if scale >= 1:
        return image

    return cv2.resize(image, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)


def save_image(image, folder, filename):
    if not cv2.imwrite(os.path.join(folder, filename), image):
        raise RuntimeError("Unable to save image")


def error_response(message, code):
    # frontend reads either "message" or "error", so send both
    return jsonify({"status": "error", "message": message, "error": message}), code


@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "success", "message": "Underwater Image Enhancement API is running"})


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "backend": "Flask",
        "message": "API is working"
    })

@app.route("/api/process", methods=["POST"])
def process_image():
    try:
        if "image" not in request.files:
            return error_response("No image file provided. Use field name 'image'.", 400)

        file = request.files["image"]

        if file.filename == "":
            return error_response("Please select an image", 400)

        if not allowed_file(file.filename):
            return error_response("Unsupported image format", 400)

        data = file.read()
        if not data:
            return error_response("Uploaded file is empty", 400)

        image = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_COLOR)
        if image is None:
            return error_response("Invalid image file", 400)

        image = resize_if_needed(image)

        uid = uuid.uuid4().hex

        # png so the saved file is the same thing the metrics were measured on
        original_name = f"{uid}_original.png"
        save_image(image, UPLOAD_FOLDER, original_name)

        input_metrics = calculate_metrics(image)

        algorithms = {}
        for name, enhanced in process_all_algorithms(image).items():
            safe_name = name.lower().replace(" ", "_").replace("-", "_")
            out_name = f"{uid}_{safe_name}.png"

            save_image(enhanced, OUTPUT_FOLDER, out_name)

            algorithms[name] = {
                "image_url": f"/outputs/{out_name}",
                "metrics": calculate_metrics(enhanced),
            }

        return jsonify({
            "status": "success",
            "message": "Image processed successfully",
            "inputImage": f"/uploads/{original_name}",
            "inputMetrics": input_metrics,
            "algorithms": algorithms,
        }), 200

    except Exception as e:
        app.logger.exception("Image processing failed")
        return error_response(str(e), 500)


@app.route("/uploads/<path:filename>")
def get_uploaded_image(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)


@app.route("/outputs/<path:filename>")
def get_output_image(filename):
    return send_from_directory(OUTPUT_FOLDER, filename)


@app.errorhandler(413)
def file_too_large(e):
    return error_response("File size exceeds the 20 MB limit", 413)


if __name__ == "__main__":
    # localhost only, debug mode shouldn't be open to the whole network
    app.run(host="127.0.0.1", port=5000, debug=True)