// app.js - Front-end logic to communicate with the Flask API

document.addEventListener('DOMContentLoaded', () => {
    const balanceForm = document.getElementById('balance-form');
    const balanceOutput = document.getElementById('balance-output');
    const paymentForm = document.getElementById('payment-form');
    const paymentStatus = document.getElementById('payment-status');

    // --- Function to check fee balance ---
    balanceForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const rollno = document.getElementById('rollno-check').value.trim();
        balanceOutput.innerHTML = `<p>Checking balance for Roll No. ${rollno}...</p>`;

        try {
            const response = await fetch(`/api/balance?rollno=${rollno}`);
            const data = await response.json();
            
            if (data.success) {
                let message;
                if (data.due_amount <= 0) {
                    message = `<p style="color: green; font-weight: bold;">Full payment complete. No dues remaining!</p>`;
                } else {
                    message = `<p>Fee Paid: ₹${data.fee_paid} / ₹${data.total_fee}</p>`;
                    message += `<p style="color: red; font-weight: bold;">Balance Due: ₹${data.due_amount}</p>`;
                }
                balanceOutput.className = 'output-message success';
                balanceOutput.innerHTML = message;
            } else {
                balanceOutput.className = 'output-message';
                balanceOutput.innerHTML = `<p style="color: #c0392b;">Error: ${data.message}</p>`;
            }
        } catch (error) {
            console.error('Fetch error:', error);
            balanceOutput.className = 'output-message';
            balanceOutput.innerHTML = `<p style="color: #c0392b;">A network error occurred. Please try again.</p>`;
        }
    });

    // --- Function to submit payment ---
    paymentForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const rollno = document.getElementById('rollno-pay').value.trim();
        const amount = document.getElementById('amount').value.trim();
        const name = document.getElementById('name').value.trim();
        
        paymentStatus.innerHTML = `<p>Processing payment of ₹${amount}...</p>`;
        
        try {
            const response = await fetch('/api/pay', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ rollno, amount, name }),
            });

            const data = await response.json();

            if (data.success) {
                paymentStatus.className = 'output-message success';
                paymentStatus.innerHTML = `<p style="color: #28a745; font-weight: bold;">✅ Success: ${data.message}</p>`;
                paymentForm.reset(); // Clear form on successful payment
            } else {
                paymentStatus.className = 'output-message';
                paymentStatus.innerHTML = `<p style="color: #c0392b;">❌ Payment Failed: ${data.message}</p>`;
            }
        } catch (error) {
            console.error('Fetch error:', error);
            paymentStatus.className = 'output-message';
            paymentStatus.innerHTML = `<p style="color: #c0392b;">A network error occurred. Please try again.</p>`;
        }
    });
});