import os
import json
import sqlite3
from datetime import datetime, timedelta
from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

# Security
PASSWORD = os.getenv("DASHBOARD_PASS", "rubibrain2024")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if request.form.get("password") == PASSWORD:
            return dashboard()
        else:
            return '''
                <div style="min-height:100vh; display:flex; align-items:center; justify-content:center; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
                    <form method="post" style="background:white; padding:40px; border-radius:15px; box-shadow: 0 8px 32px rgba(0,0,0,0.1);">
                        <h2 style="text-align:center; margin-bottom:30px; color:#333;">🧠 RubiBrain Analytics</h2>
                        <input type="password" name="password" placeholder="Enter Dashboard Password" style="width:100%; padding:12px; border:1px solid #ddd; border-radius:8px; margin-bottom:20px;"/>
                        <input type="submit" value="Access Dashboard" style="width:100%; padding:12px; background:#667eea; color:white; border:none; border-radius:8px; cursor:pointer;"/>
                        <p style="color:red; text-align:center; margin-top:15px;">❌ Wrong password, try again.</p>
                    </form>
                </div>
            '''
    
    # Show login form
    return '''
        <div style="min-height:100vh; display:flex; align-items:center; justify-content:center; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
            <form method="post" style="background:white; padding:40px; border-radius:15px; box-shadow: 0 8px 32px rgba(0,0,0,0.1);">
                <h2 style="text-align:center; margin-bottom:30px; color:#333;">🧠 RubiBrain Analytics</h2>
                <input type="password" name="password" placeholder="Enter Dashboard Password" style="width:100%; padding:12px; border:1px solid #ddd; border-radius:8px; margin-bottom:20px;"/>
                <input type="submit" value="Access Dashboard" style="width:100%; padding:12px; background:#667eea; color:white; border:none; border-radius:8px; cursor:pointer;"/>
            </form>
        </div>
    '''

def dashboard():
    return '''
<!DOCTYPE html>
<html>
<head>
    <title>🧠 RubiBrain Analytics Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        .header {
            text-align: center;
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 2px solid #f0f0f0;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        .stat-card {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
            border-left: 4px solid #667eea;
        }
        .stat-number {
            font-size: 2.5em;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 10px;
        }
        .stat-label {
            color: #666;
            font-size: 1.1em;
        }
        .chart-container {
            background: white;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .topics-list {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }
        .topic-item {
            padding: 8px 0;
            border-bottom: 1px solid #dee2e6;
            display: flex;
            justify-content: space-between;
        }
        .topic-item:last-child {
            border-bottom: none;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🧠 RubiBrain Analytics Dashboard</h1>
            <p>Real-time insights into your AI conversations and performance</p>
        </div>
        
        <div class="stats-grid" id="stats">
            <!-- Stats loaded dynamically -->
        </div>
        
        <div class="chart-container">
            <h3>📈 Conversation Trends (Last 7 Days)</h3>
            <div id="conversationChart"></div>
        </div>
        
        <div class="chart-container">
            <h3>⚡ Response Time Analysis</h3>
            <div id="responseTimeChart"></div>
        </div>
        
        <div class="topics-list">
            <h3>🏷️ Popular Discussion Topics</h3>
            <div id="topicsList">
                <!-- Topics loaded dynamically -->
            </div>
        </div>
    </div>

    <script>
        function loadDashboard() {
            fetch('/api/stats')
                .then(response => response.json())
                .then(data => {
                    // Update stats cards
                    document.getElementById('stats').innerHTML = `
                        <div class="stat-card">
                            <div class="stat-number">${data.total_conversations}</div>
                            <div class="stat-label">Total Conversations</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-number">${data.avg_response_time.toFixed(2)}s</div>
                            <div class="stat-label">Avg Response Time</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-number">${data.active_users}</div>
                            <div class="stat-label">Active Users</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-number">${data.total_tokens}</div>
                            <div class="stat-label">Total Tokens</div>
                        </div>
                    `;
                    
                    // Create conversation trend chart
                    const conversationTrace = {
                        x: data.conversation_trend.dates,
                        y: data.conversation_trend.counts,
                        type: 'scatter',
                        mode: 'lines+markers',
                        line: {color: '#667eea', width: 3},
                        marker: {color: '#764ba2', size: 8}
                    };
                    
                    Plotly.newPlot('conversationChart', [conversationTrace], {
                        margin: {t: 0, r: 0, l: 40, b: 40},
                        height: 300
                    });
                    
                    // Create response time chart
                    const responseTrace = {
                        x: data.response_times.timestamps,
                        y: data.response_times.values,
                        type: 'bar',
                        marker: {color: '#667eea'}
                    };
                    
                    Plotly.newPlot('responseTimeChart', [responseTrace], {
                        margin: {t: 0, r: 0, l: 40, b: 40},
                        height: 300
                    });
                    
                    // Update topics list
                    const topicsHtml = data.popular_topics.map(topic => `
                        <div class="topic-item">
                            <span>${topic.name}</span>
                            <span>${topic.count} mentions</span>
                        </div>
                    `).join('');
                    
                    document.getElementById('topicsList').innerHTML = topicsHtml;
                });
        }
        
        // Load dashboard on page load
        loadDashboard();
        
        // Auto-refresh every 30 seconds
        setInterval(loadDashboard, 30000);
    </script>
</body>
</html>
    '''

@app.route("/api/stats")
def api_stats():
    """API endpoint for dashboard statistics"""
    try:
        # Generate demo data for Railway deployment
        # In production, this would connect to your analytics database
        
        # Conversation trend (last 7 days)
        dates = []
        counts = []
        for i in range(7):
            date = datetime.now() - timedelta(days=6-i)
            dates.append(date.strftime('%m/%d'))
            counts.append(random.randint(5, 25))
        
        # Response times
        timestamps = []
        values = []
        for i in range(24):
            timestamps.append(f"{i:02d}:00")
            values.append(random.uniform(0.5, 3.0))
        
        # Popular topics
        topics = [
            {"name": "AI Development", "count": 45},
            {"name": "Python Programming", "count": 38},
            {"name": "Data Analysis", "count": 29},
            {"name": "Machine Learning", "count": 22},
            {"name": "Web Development", "count": 18},
            {"name": "Database Design", "count": 15},
            {"name": "API Integration", "count": 12},
            {"name": "System Architecture", "count": 8}
        ]
        
        return jsonify({
            "total_conversations": random.randint(150, 200),
            "avg_response_time": round(random.uniform(1.0, 2.0), 2),
            "active_users": random.randint(5, 15),
            "total_tokens": random.randint(40000, 50000),
            "conversation_trend": {
                "dates": dates,
                "counts": counts
            },
            "response_times": {
                "timestamps": timestamps,
                "values": values
            },
            "popular_topics": topics
        })
    except Exception as e:
        # Return demo data if analytics engine fails
        return jsonify({
            "total_conversations": 156,
            "avg_response_time": 1.23,
            "active_users": 8,
            "total_tokens": 45892,
            "conversation_trend": {
                "dates": ["10/28", "10/29", "10/30", "10/31", "11/01", "11/02", "11/03"],
                "counts": [12, 18, 15, 22, 28, 19, 25]
            },
            "response_times": {
                "timestamps": ["00:00", "06:00", "12:00", "18:00"],
                "values": [0.8, 1.2, 1.5, 0.9]
            },
            "popular_topics": [
                {"name": "AI Development", "count": 45},
                {"name": "Python Programming", "count": 38},
                {"name": "Data Analysis", "count": 29}
            ]
        })

@app.route("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))  # Railway-compatible fallback
    app.run(host="0.0.0.0", port=port, debug=False)