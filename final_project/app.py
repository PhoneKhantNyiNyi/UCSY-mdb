from flask import Flask, render_template, redirect, request
from cs50 import SQL


app = Flask(__name__)
db = SQL("sqlite:///ucsy.db")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/software-engineering", methods=["POST"])
def software_engineering():
    major = "Software Engineering"
    description = "Software engineering is the application of engineering principles to software development in a methodical way. It involves the design, development, testing, and maintenance of software applications."
    job_opportunities = "software engineer, software developer, software architect, quality assurance engineer, project manager"
    subjects = "programming, data structures, algorithms, software design, software testing, project management"
    difficulty = db.execute("SELECT AVG(difficulty) FROM major WHERE major = ?", major)[0]["AVG(difficulty)"]
    satisfaction = db.execute("SELECT AVG(satisfaction) FROM major WHERE major = ?", major)[0]["AVG(satisfaction)"]
    # If there is no data yet the AVG will be None — show a friendly placeholder
    difficulty = round(difficulty, 1) if difficulty is not None else "N/A"
    satisfaction = round(satisfaction, 1) if satisfaction is not None else "N/A"
    pros = ["High demand for software engineers", "Good salary potential", "Opportunities for creativity and innovation"]
    cons = ["High stress levels", "Constantly evolving technology", "Need for continuous learning"]
    advices = db.execute("SELECT name, semester, advice FROM major where major = 'Software Engineering'")
    return render_template("majors.html", major=major, description=description, job_opportunities=job_opportunities, subjects=subjects, difficulty=difficulty, satisfaction=satisfaction, pros=pros, cons=cons, advices=advices)

@app.route("/cyber-security", methods=["POST"])
def cyber_security():
    major = "Cyber Security"
    description = "Cyber security is the practice of protecting computer systems and networks from digital attacks, theft, and damage. It involves implementing security measures to safeguard sensitive information and ensure the integrity of data."
    job_opportunities = "cyber security analyst, information security manager, penetration tester, security consultant, security engineer"
    subjects = "network security, cryptography, ethical hacking, risk management, incident response"
    difficulty = db.execute("SELECT AVG(difficulty) FROM major WHERE major = ?", major)[0]["AVG(difficulty)"]
    satisfaction = db.execute("SELECT AVG(satisfaction) FROM major WHERE major = ?", major)[0]["AVG(satisfaction)"]
    difficulty = round(difficulty, 1) if difficulty is not None else "N/A"
    satisfaction = round(satisfaction, 1) if satisfaction is not None else "N/A"
    pros = ["Growing demand for cyber security professionals", "Opportunities for career advancement", "High earning potential"]
    cons = ["Constantly evolving threats", "High stress levels", "Need for continuous learning"]
    advices = db.execute("SELECT name, semester, advice FROM major where major = 'Cyber Security'")
    return render_template("majors.html", major=major, description=description, job_opportunities=job_opportunities, subjects=subjects, difficulty=difficulty, satisfaction=satisfaction, pros=pros, cons=cons, advices=advices)


@app.route("/knowledge-engineering", methods=["POST"])
def knowledge_engineering():
    major = "Knowledge Engineering"
    description = "Knowledge engineering is the study of the methods and techniques for representing and reasoning about knowledge in artificial intelligence systems."
    job_opportunities = "knowledge engineer, AI researcher, data scientist, systems analyst"
    subjects = "artificial intelligence, machine learning, knowledge representation, reasoning systems"
    difficulty = db.execute("SELECT AVG(difficulty) FROM major WHERE major = ?", major)[0]["AVG(difficulty)"]
    satisfaction = db.execute("SELECT AVG(satisfaction) FROM major WHERE major = ?", major)[0]["AVG(satisfaction)"]
    difficulty = round(difficulty, 1) if difficulty is not None else "N/A"
    satisfaction = round(satisfaction, 1) if satisfaction is not None else "N/A"
    pros = ["Opportunities for innovation", "High demand for AI professionals", "Diverse career paths"]
    cons = ["Complex problem-solving", "Rapidly changing field", "High competition"]
    advices = db.execute("SELECT name, semester, advice FROM major where major = 'Knowledge Engineering'")
    return render_template("majors.html", major=major, description=description, job_opportunities=job_opportunities, subjects=subjects, difficulty=difficulty, satisfaction=satisfaction, pros=pros, cons=cons, advices=advices)

@app.route("/business-information-systems", methods=["POST"])
def business_information_systems():
    major = "Business Information Systems"
    description = "Business Information Systems is the study of how information technology can be used to support and improve business processes and decision-making."
    job_opportunities = "business analyst, systems analyst, IT project manager, business intelligence analyst, IT consultant"
    subjects = "business analysis, systems analysis, project management, business intelligence, IT strategy"
    difficulty = db.execute("SELECT AVG(difficulty) FROM major WHERE major = ?", major)[0]["AVG(difficulty)"]
    satisfaction = db.execute("SELECT AVG(satisfaction) FROM major WHERE major = ?", major)[0]["AVG(satisfaction)"]
    difficulty = round(difficulty, 1) if difficulty is not None else "N/A"
    satisfaction = round(satisfaction, 1) if satisfaction is not None else "N/A"
    pros = ["Opportunities for career advancement", "High demand for IT professionals in business", "Diverse career paths"]
    cons = ["High stress levels", "Need for continuous learning",   "Complex problem-solving"]
    advices = db.execute("SELECT name, semester, advice FROM major where major = 'Business Information Systems'")
    return render_template("majors.html", major=major, description=description, job_opportunities=job_opportunities, subjects=subjects, difficulty=difficulty, satisfaction=satisfaction, pros=pros, cons=cons, advices=advices)


@app.route("/high-performance-computing", methods=["POST"])
def high_performance_computing():
    major = "High Performance Computing"
    description = "High Performance Computing (HPC) focuses on designing and using supercomputers and parallel processing techniques to solve complex computational problems at large scale."
    job_opportunities = "HPC engineer, computational scientist, research scientist, parallel programmer, systems architect"
    subjects = "parallel programming, distributed systems, numerical methods, performance optimization, cluster management"
    difficulty = db.execute("SELECT AVG(difficulty) FROM major WHERE major = ?", major)[0]["AVG(difficulty)"]
    satisfaction = db.execute("SELECT AVG(satisfaction) FROM major WHERE major = ?", major)[0]["AVG(satisfaction)"]
    difficulty = round(difficulty, 1) if difficulty is not None else "N/A"
    satisfaction = round(satisfaction, 1) if satisfaction is not None else "N/A"
    pros = ["Work on cutting-edge scientific problems", "Strong demand in research and industry", "Opportunities to optimize and scale systems"]
    cons = ["Steep learning curve for parallel programming", "Requires understanding of low-level performance details", "Access to specialized hardware may be limited"]
    advices = db.execute("SELECT name, semester, advice FROM major where major = 'High Performance Computing'")
    return render_template("majors.html", major=major, description=description, job_opportunities=job_opportunities, subjects=subjects, difficulty=difficulty, satisfaction=satisfaction, pros=pros, cons=cons, advices=advices)


@app.route("/embedded-systems", methods=["POST"])
def embedded_systems():
    major = "Embedded Systems"
    description = "Embedded Systems focuses on designing computing systems that are part of larger devices, combining hardware and software to perform dedicated functions."
    job_opportunities = "embedded software engineer, firmware developer, IoT engineer, systems integrator, hardware-software engineer"
    subjects = "microcontrollers, real-time systems, embedded C/C++, electronics, interfacing, RTOS"
    difficulty = db.execute("SELECT AVG(difficulty) FROM major WHERE major = ?", major)[0]["AVG(difficulty)"]
    satisfaction = db.execute("SELECT AVG(satisfaction) FROM major WHERE major = ?", major)[0]["AVG(satisfaction)"]
    difficulty = round(difficulty, 1) if difficulty is not None else "N/A"
    satisfaction = round(satisfaction, 1) if satisfaction is not None else "N/A"
    pros = ["Hands-on experience with hardware and software", "Wide applicability across industries", "Strong demand for IoT applications"]
    cons = ["Requires knowledge of electronics and low-level programming", "Debugging can be hardware-dependent", "Resource-constrained environments"]
    advices = db.execute("SELECT name, semester, advice FROM major where major = 'Embedded Systems'")
    return render_template("majors.html", major=major, description=description, job_opportunities=job_opportunities, subjects=subjects, difficulty=difficulty, satisfaction=satisfaction, pros=pros, cons=cons, advices=advices)


@app.route("/computer-communication-networks", methods=["POST"])
def computer_communication_networks():
    major = "Computer Communication and Networks"
    description = "This major covers the principles and practice of designing, implementing, and managing computer networks and communication systems."
    job_opportunities = "network engineer, network architect, systems administrator, network security analyst, telecom engineer"
    subjects = "networking fundamentals, routing and switching, wireless communications, network protocols, network security"
    difficulty = db.execute("SELECT AVG(difficulty) FROM major WHERE major = ?", major)[0]["AVG(difficulty)"]
    satisfaction = db.execute("SELECT AVG(satisfaction) FROM major WHERE major = ?", major)[0]["AVG(satisfaction)"]
    difficulty = round(difficulty, 1) if difficulty is not None else "N/A"
    satisfaction = round(satisfaction, 1) if satisfaction is not None else "N/A"
    pros = ["Foundational for modern internet and telecom", "Strong industry demand", "Clear career progression paths"]
    cons = ["Requires understanding of complex protocols", "May involve on-call/network outages troubleshooting", "Continuous learning for new standards"]
    advices = db.execute("SELECT name, semester, advice FROM major where major = 'Computer Communication and Networks'")
    return render_template("majors.html", major=major, description=description, job_opportunities=job_opportunities, subjects=subjects, difficulty=difficulty, satisfaction=satisfaction, pros=pros, cons=cons, advices=advices)

@app.route("/submit", methods=["POST"])
def form():
    if request.method == "POST":
        name = request.form.get("name")
        semester = request.form.get("semester")
        major = request.form.get("major")
        difficulty = request.form.get("difficulty")
        satisfaction = request.form.get("satisfaction")
        advice = request.form.get("advice")
        existing_name = db.execute("SELECT * FROM major WHERE name = ? AND major = ?", name, major)

        if existing_name:
            return render_template("form.html", error="You have already submitted advice for this major.")

        if not name or not semester or not major or not advice:
            return render_template("form.html", error="Please fill in all fields.")

        if semester not in ["4", "5", "6", "7", "8"]:
            return render_template("form.html", error="Please select a valid semester.")

        if major not in ["Software Engineering", "Cyber Security", "Knowledge Engineering", "Business Information Systems", "High Performance Computing", "Embedded Systems", "Computer Communication and Networks"]:
            return render_template("form.html", error="Please select a valid major.")

        if difficulty not in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
            return render_template("form.html", error="Please select a valid difficulty rating.")

        if satisfaction not in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
            return render_template("form.html", error="Please select a valid satisfaction rating.")

        if len(advice) > 500:
            return render_template("form.html", error="Advice must be less than 500 characters.")

        db.execute("INSERT INTO major (name, semester, major,difficulty, satisfaction, advice) VALUES (?, ?, ?, ?, ?, ?)", name, semester, major, difficulty, satisfaction, advice)
        return redirect("/")


@app.route("/form")
def show_form():
    return render_template("form.html")
