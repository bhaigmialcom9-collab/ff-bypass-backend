from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Yahan un UIDs ki list dalein jinhe aap VIP access dena chahte hain
WHITELISTED_UIDS = ["123456789", "987654321", "ROHAN_VIP_ID"]

@app.route('/bypass', methods=['POST'])
def handle_bypass():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "No data received"}), 400

    user_uid = data.get("uid")

    if user_uid in WHITELISTED_UIDS:
        return jsonify({
            "status": "success",
            "message": "Access Granted",
            "spoofed_id": "VIP_SPOOFED_ACTIVE"
        }), 200
    else:
        return jsonify({
            "status": "failed",
            "message": "Aapki UID Whitelisted nahi hai!"
        }), 403

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
