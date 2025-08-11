from flask import Flask, jsonify
import os, logging, sys

# 配置日志输出到文件
log_file = "/app/logs/api.log"
os.makedirs(os.path.dirname(log_file), exist_ok=True)
logging.basicConfig(filename=log_file, level=logging.INFO)

app = Flask(__name__)
MODEL_PATH = "/app/models/model.txt"

@app.route("/")
def predict():
    app.logger.info(f"Received a request.")
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "r") as f:
            model_content = f.read().strip()
        app.logger.info("Prediction successful.")
        return jsonify(status="success", model=model_content)
    else:
        app.logger.error("Model file not found!")
        return jsonify(status="error", message="Model not found!"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
