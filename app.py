from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Dummy Data Setup
speakers = {
    "S1": {"first_name": "Sundar", "last_name": "Pichai", "linkedin": "https://linkedin.com/in/sundarpichai"},
    "S2": {"first_name": "Thomas", "last_name": "Kurian", "linkedin": "https://linkedin.com/in/thomaskurian"},
    "S3": {"first_name": "Kelsey", "last_name": "Hightower", "linkedin": "https://linkedin.com/in/kelseyhightower"},
    "S4": {"first_name": "Priyanka", "last_name": "Vergadia", "linkedin": "https://linkedin.com/in/pvergadia"},
    "S5": {"first_name": "Jeff", "last_name": "Dean", "linkedin": "https://linkedin.com/in/jeffdean"},
}

talks = [
    {
        "id": "T1", "title": "Keynote: The Future of Google Cloud", 
        "speakers": [speakers["S1"], speakers["S2"]],
        "category": "1", "description": "Opening keynote on the future roadmap for Google Cloud Platform and AI.",
        "time": "09:00 AM - 10:00 AM"
    },
    {
        "id": "T2", "title": "Kubernetes and Container Ecosystem",
        "speakers": [speakers["S3"]],
        "category": "2", "description": "Deep dive into GKE and the broader container ecosystem.",
        "time": "10:00 AM - 11:00 AM"
    },
    {
        "id": "T3", "title": "Serverless Data Processing with Dataflow",
        "speakers": [speakers["S4"]],
        "category": "1", "description": "Building scalable data pipelines effortlessly using Cloud Dataflow.",
        "time": "11:00 AM - 12:00 PM"
    },
    {
        "id": "B1", "title": "Lunch Break",
        "speakers": [],
        "category": "Break", "description": "A 60-minute lunch break and networking session.",
        "time": "12:00 PM - 01:00 PM",
        "is_break": True
    },
    {
        "id": "T4", "title": "Generative AI on Google Cloud",
        "speakers": [speakers["S5"]],
        "category": "2", "description": "Harnessing the power of Gemini and Vertex AI for enterprise.",
        "time": "01:00 PM - 02:00 PM"
    },
    {
        "id": "T5", "title": "Zero Trust Security Model",
        "speakers": [speakers["S2"], speakers["S4"]],
        "category": "1", "description": "Implementing zero trust architecture on GCP using BeyondCorp.",
        "time": "02:00 PM - 03:00 PM"
    },
    {
        "id": "T6", "title": "Multi-Cloud Strategy with Anthos",
        "speakers": [speakers["S3"]],
        "category": "2", "description": "Managing multi-cloud and hybrid environments natively through Anthos.",
        "time": "03:00 PM - 04:00 PM"
    },
    {
        "id": "T7", "title": "Scaling databases globally with Cloud Spanner",
        "speakers": [speakers["S1"]],
        "category": "1", "description": "An introduction to relational, globally consistent databases.",
        "time": "04:00 PM - 05:00 PM"
    },
    {
        "id": "T8", "title": "Closing Remarks & Q&A",
        "speakers": [speakers["S5"], speakers["S3"]],
        "category": "2", "description": "Summary of the event, next steps, and an open floor for audience Q&A.",
        "time": "05:00 PM - 06:00 PM"
    }
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/talks")
def api_talks():
    search_query = request.args.get('search', '').lower()
    search_category = request.args.get('category', '').lower()
    
    filtered_talks = []
    
    for t in talks:
        if t.get("is_break"):
            # Always show the lunch break, or maybe exclude it if search is active? 
            # Better to show it if search is empty, hide if searching.
            if not search_query and not search_category:
                filtered_talks.append(t)
            continue
            
        match_title = search_query in t["title"].lower()
        match_speaker = any(search_query in f"{s['first_name']} {s['last_name']}".lower() for s in t["speakers"])
        match_search = match_title or match_speaker or not search_query
        
        match_cat = not search_category or search_category == t["category"]
        
        if match_search and match_cat:
            filtered_talks.append(t)
            
    return jsonify(filtered_talks)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
