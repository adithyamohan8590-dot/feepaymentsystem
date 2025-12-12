# app.py - The Flask Back-end Server
from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DATABASE = 'student_fees.db'
TOTAL_FEE = 3000 # Max fee limit from your original code

def get_db_connection():
    """Connects to the SQLite database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row # Allows fetching rows as dictionaries
    return conn

def init_db():
    """Initializes the database table if it doesn't exist."""
    conn = get_db_connection()
    # Schema: rollno (TEXT, Primary Key), name (TEXT), fee_paid (INTEGER)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            rollno TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            fee_paid INTEGER NOT NULL DEFAULT 0
        );
    ''')
    conn.commit()
    conn.close()

# Run initialization when the app starts
init_db()

# --- API Endpoints ---

@app.route('/api/balance', methods=['GET'])
def feebalance_api():
    """Checks the outstanding fee balance for a student."""
    rollno = request.args.get('rollno')
    if not rollno:
        return jsonify({"success": False, "message": "Roll Number is required."}), 400

    conn = get_db_connection()
    student = conn.execute('SELECT fee_paid FROM students WHERE rollno = ?', (rollno,)).fetchone()
    conn.close()

    if student is None:
        return jsonify({"success": False, "message": f"Record for Roll No. {rollno} not found."}), 404

    fee_paid = student['fee_paid']
    due_amount = TOTAL_FEE - fee_paid
    
    return jsonify({
        "success": True,
        "rollno": rollno,
        "total_fee": TOTAL_FEE,
        "fee_paid": fee_paid,
        "due_amount": due_amount
    })


@app.route('/api/pay', methods=['POST'])
def feepay_api():
    """Processes a fee payment and updates the record."""
    data = request.json
    rollno = data.get('rollno')
    amount = data.get('amount')
    name = data.get('name')

    if not all([rollno, amount, name]):
        return jsonify({"success": False, "message": "Missing required fields."}), 400

    try:
        payment_amount = int(amount)
        if payment_amount <= 0:
             return jsonify({"success": False, "message": "Payment amount must be positive."}), 400
    except ValueError:
        return jsonify({"success": False, "message": "Invalid payment amount format."}), 400

    conn = get_db_connection()
    
    # 1. Check if student exists
    student = conn.execute('SELECT fee_paid FROM students WHERE rollno = ?', (rollno,)).fetchone()
    
    if student is None:
        # If record is not found, attempt to add the record (assuming this is a new student's first payment)
        try:
             conn.execute('INSERT INTO students (rollno, name, fee_paid) VALUES (?, ?, ?)', 
                          (rollno, name, payment_amount))
             conn.commit()
             conn.close()
             new_due = TOTAL_FEE - payment_amount
             return jsonify({
                "success": True, 
                "message": f"New record created and payment of ₹{payment_amount} processed. Balance due: ₹{new_due}."
            }), 201
        except sqlite3.IntegrityError:
             conn.close()
             return jsonify({"success": False, "message": "Error creating new record."}), 500

    else:
        # 2. Update existing record
        current_paid = student['fee_paid']
        new_total_paid = current_paid + payment_amount
        
        if new_total_paid > TOTAL_FEE:
            conn.close()
            return jsonify({
                "success": False,
                "message": f"Payment of ₹{payment_amount} exceeds the remaining balance. Max fee is ₹{TOTAL_FEE}."
            }), 400

        conn.execute('UPDATE students SET fee_paid = ? WHERE rollno = ?', (new_total_paid, rollno))
        conn.commit()
        conn.close()
        
        remaining_due = TOTAL_FEE - new_total_paid
        message = f"Payment of ₹{payment_amount} successful. "
        message += "Full payment complete!" if remaining_due == 0 else f"New balance due: ₹{remaining_due}."

        return jsonify({"success": True, "message": message})


# --- Static file serving for the front-end (index.html, styles.css) ---
@app.route('/')
def serve_front_end():
    """Serves the main HTML page (feepay.html)."""
    # NOTE: In a real project, you would use send_from_directory
    # For this demonstration, assume 'feepay.html' is in the same directory.
    try:
        with open('feepay.html', 'r') as f:
            return f.read()
    except FileNotFoundError:
        return "<h1>Error: feepay.html not found.</h1><p>Please ensure you have saved the HTML file.</p>", 500


if __name__ == '__main__':
    # Use 0.0.0.0 for external access in deployment, or 127.0.0.1 for local testing
    app.run(debug=True, host='127.0.0.1', port=5000)