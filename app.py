import psutil
from flask import Flask, render_template

# Initialize the Flask web application backend
app = Flask(__name__)

@app.route("/")
def index():
    # 1. Fetch live hardware metric percentages
    cpu_percent = psutil.cpu_percent(interval=1)
    mem_percent = psutil.virtual_memory().percent
    
    # 2. Monitoring threshold logic 
    message = None
    if cpu_percent > 80 or mem_percent > 80:
        message = "High CPU or Memory Utilization detected. Please scale up."
    return render_template("index.html", cpu_metric=cpu_percent, mem_metric=mem_percent, message=message)

    
    # 3. Return the data payload as text to the web browser
    # (Includes the alert message if thresholds are breached)
    if message:
        return f"CPU Utilization: {cpu_percent}% | Memory Utilization: {mem_percent}% \nALERT: {message}"
    
    return f"CPU Utilization: {cpu_percent}% and Memory Utilization: {mem_percent}%"

# Only launch the server engine if this file is run directly
if __name__ == '__main__':
    # host='0.0.0.0' allows external Kubernetes nodes to reach this endpoint
    app.run(debug=True, host='0.0.0.0', port=5000)