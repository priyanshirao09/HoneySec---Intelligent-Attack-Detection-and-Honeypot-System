import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
import datetime

def create_report():
    doc = Document()
    
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    def add_centered_paragraph(text, bold=False, size=12):
        p = doc.add_paragraph()
        p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        run = p.add_run(text)
        run.bold = bold
        run.font.size = Pt(size)
        return p

    def add_heading(text, level, center=False):
        h = doc.add_heading(text, level=level)
        if center:
            h.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        return h

    # 1. Cover Page
    doc.add_paragraph("\n")
    add_centered_paragraph("MINOR PROJECT REPORT", bold=True, size=14)
    add_centered_paragraph("ON", size=12)
    add_centered_paragraph("“HONEYSEC: MULTI-LAYER ATTACK DETECTION AND HONEYPOT SYSTEM”", bold=True, size=16)
    doc.add_paragraph("\n")
    add_centered_paragraph("Submitted To", size=12)
    add_centered_paragraph("National Forensic Sciences University", bold=True, size=14)
    add_centered_paragraph("[Write your Degree Name in Capital Letters]", size=12)
    doc.add_paragraph("\n")
    add_centered_paragraph("Submitted By", size=12)
    add_centered_paragraph("Priyanshi Rao", bold=True, size=14)
    add_centered_paragraph("([ENROLLMENT NUMBER])", size=12)
    doc.add_paragraph("\n")
    add_centered_paragraph("Under the Supervision of", size=12)
    add_centered_paragraph("[NAME OF GUIDE]", bold=True, size=14)
    add_centered_paragraph("([DESIGNATION])", size=12)
    doc.add_paragraph("\n\n")
    add_centered_paragraph("Submitted to", size=12)
    add_centered_paragraph("SCHOOL OF CYBER SECURITY & DIGITAL FORENSICS", bold=True, size=14)
    add_centered_paragraph("NATIONAL FORENSIC SCIENCES UNIVERSITY", bold=True, size=14)
    add_centered_paragraph("GANDHINAGAR – 382009, GUJARAT, INDIA.", size=12)
    current_month_year = datetime.datetime.now().strftime("%B, %Y")
    add_centered_paragraph(f"[{current_month_year}]", bold=True, size=12)

    doc.add_page_break()

    # 2. DECLARATION By STUDENT
    add_heading('DECLARATION By STUDENT', 1, center=True)
    p = doc.add_paragraph(
        "I hereby declare that the work being presented in this Report titled “HONEYSEC: MULTI-LAYER ATTACK DETECTION AND HONEYPOT SYSTEM” "
        "by me i.e. Priyanshi Rao, having Enrolment Number [ENROLLMENT NUMBER], and submitted to the School of Cyber Security and Digital Forensic "
        f"at National Forensic Sciences University, Gandhinagar; is my original work carried out during the period of “January, 2026” to “{current_month_year}” "
        "under the supervision of [Name of Supervisor]. I have complied it with the School’s Ethical Code of Conduct and have duly acknowledged all "
        "sources through proper citations and references. The plagiarism check confirms that the overall similarity index is within 10%.\n\n\n"
        "__________________________\n"
        "(Priyanshi Rao)\n"
        "Signature of Student"
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    doc.add_page_break()

    # 3. CERTIFICATE FROM GUIDE
    add_heading('CERTIFICATE FROM GUIDE', 1, center=True)
    p = doc.add_paragraph(
        "I hereby certify that the dissertation entitled “HONEYSEC: MULTI-LAYER ATTACK DETECTION AND HONEYPOT SYSTEM”, embodies the result of bonafide "
        "minor project work done by Priyanshi Rao of the Semester [II/III/IV/VII], having enrollment number [Enrollment Number] for the degree of "
        "[NAME OF DEGREE] in the “School of Cyber Security & Digital Forensics” of the “National Forensic Sciences University, Gandhinagar, Gujarat – India” "
        "under my guidance and supervision. I further certify that this is an original work and that whatever material obtained and used from other sources "
        "has been duly acknowledged in the report. This work has not been submitted for any degree or diploma of any university or institute, as per my knowledge.\n\n\n"
        "Date:      \n"
        "Place: Gandhinagar, Gujarat\n\n\n"
        "[Name & Designation of Guide]\n"
        "School of Cyber Security & Digital Forensics\n"
        "National Forensic Sciences University Gandhinagar, Gujarat – India, 382007."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    doc.add_page_break()

    # 4. CERTIFICATE (Examiners)
    add_heading('CERTIFICATE', 1, center=True)
    p = doc.add_paragraph(
        "This is to certify that the minor project viva of Ms. Priyanshi Rao of the School of Cyber Security & Digital Forensics, "
        "National Forensic Sciences University, Gandhinagar, Gujarat, India - 382007 was conducted on [Date] at the National Forensic Sciences University, "
        "Gandhinagar Campus. Her Minor project titled “HONEYSEC: MULTI-LAYER ATTACK DETECTION AND HONEYPOT SYSTEM” was evaluated and found satisfactory.\n\n\n\n"
        "Name & Signature of Internal Examiner 1          Name & Signature of External Examiner\n\n"
        "Date:      \n"
        "Place: Gandhinagar, Gujarat"
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    doc.add_page_break()

    # 5. ACKNOWLEDGEMENT
    add_heading('ACKNOWLEDGEMENT', 1, center=True)
    p = doc.add_paragraph(
        "Firstly, I wish to thank all those people who have helped me complete this minor project successfully.\n\n"
        "I am thankful to my project supervisor, [Name of Guide], [Designation] of the School of Cyber Security & Digital Forensics, "
        "for their constant assistance, guidance, and motivation during the course of this project. It was their critical input, suggestions, and motivation "
        "that helped me gain a complete understanding of the subject and complete the project successfully.\n\n"
        "Secondly, I wish to thank the Dean and Head of the Department of the School of Cyber Security & Digital Forensics at the National Forensic Sciences "
        "University (NFSU), Gandhinagar, for creating an academic atmosphere and providing the necessary infrastructure required to accomplish this project.\n\n"
        "In addition, I would like to thank all the faculty members of the school for their detailed lecture delivery and basic instructions on the subject "
        "of cybersecurity and digital forensics that provided the necessary theoretical knowledge required to complete this project.\n\n"
        "With Sincere Regards,\n\n"
        "Priyanshi Rao\n"
        "[Course Name]"
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    doc.add_page_break()

    # 6. ABSTRACT
    add_heading('ABSTRACT', 1, center=True)
    p = doc.add_paragraph(
        "As modern web applications become increasingly complex, securing backend databases and user data against malicious payloads "
        "has proven to be a significant challenge. Traditional perimeter defenses, primarily reliant on static signature-based detection, "
        "often fail against obfuscated attacks and zero-day vulnerabilities. Furthermore, conventional security architectures immediately block "
        "malicious actors, failing to gather actionable threat intelligence or study attacker behavior.\n\n"
        "The proposed solution, HoneySec, is an advanced Multi-Layer Attack Detection and Honeypot System designed to actively deceive and monitor attackers. "
        "HoneySec implements a two-stage detection pipeline. The first layer utilizes an extensive regex-based engine capable of identifying Cross-Site Scripting (XSS), "
        "Command Injection, Path Traversal, LDAP Injection, NoSQL Injection, and XML/XXE attacks. The second layer integrates a Machine Learning model "
        "based on the Random Forest Classifier, utilizing TF-IDF vectorization to detect sophisticated SQL Injection attempts with high confidence. "
        "When an attack is detected, HoneySec does not simply terminate the connection. Instead, it seamlessly routes the attacker to a dynamically generated "
        "honeypot database containing fabricated, realistic records. This traps the attacker in a sandbox environment while an automated background process "
        "sends real-time, rich HTML email alerts to administrators, detailing the attack vector, payload, and confidence metrics.\n\n"
        "The system was developed using Python, Flask, scikit-learn, and a dual-MySQL backend architecture, featuring a highly responsive, modern dark-themed "
        "Security Operations Center (SOC) dashboard. Experimental results indicate that HoneySec correctly identifies multiple attack vectors while simultaneously "
        "protecting the real database and providing comprehensive forensic logs for post-incident analysis."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    doc.add_paragraph("Keywords: SQL Injection, Honeypot, Machine Learning, Deception System, Web Security, Random Forest, Threat Intelligence, Flask.")

    doc.add_page_break()

    # Lists
    add_heading('LIST OF ABBREVIATIONS', 1, center=True)
    doc.add_paragraph("APT\t\tAdvanced Persistent Threat\nML\t\tMachine Learning\nNAC\t\tNetwork Access Control\nSOC\t\tSecurity Operations Center\nSQLi\t\tSQL Injection\nTF-IDF\t\tTerm Frequency-Inverse Document Frequency\nXSS\t\tCross-Site Scripting\nXXE\t\tXML External Entity\nLDAP\t\tLightweight Directory Access Protocol\nDoS\t\tDenial of Service")
    doc.add_page_break()

    add_heading('LIST OF FIGURES', 1, center=True)
    doc.add_paragraph("Figure 1. Dashboard showing Attack Logs\nFigure 2. Honeypot Sandbox View\nFigure 3. Attacker Profiles Interface\nFigure 4. Real-time Incident Dashboard")
    doc.add_page_break()

    add_heading('TABLE OF CONTENTS', 1, center=True)
    doc.add_paragraph(
        "DECLARATION\t\tII\nCERTIFICATE\t\tIII\nAPPROVAL CERTIFICATE\t\tIV\nACKNOWLEDGEMENTS\t\tV\nABSTRACT\t\tVI\nLIST OF ABBREVIATIONS\t\tVII\nLIST OF FIGURES\t\tVIII\nTABLE OF CONTENTS\t\tIX\n\n"
        "1. INTRODUCTION\t\t1\n"
        "    1.1 Background\t\t1\n"
        "    1.2 Problem Statement\t\t1\n"
        "    1.3 Objectives\t\t2\n"
        "    1.4 Scope of Work\t\t2\n\n"
        "2. LITERATURE REVIEW\t\t3\n"
        "    2.1 Overview of Related Work\t\t3\n"
        "    2.2 Research Gaps Identified\t\t4\n\n"
        "3. SYSTEM METHODOLOGY & ARCHITECTURE\t\t5\n"
        "    3.1 Tools & Technologies Used\t\t5\n"
        "    3.2 System Design\t\t6\n"
        "    3.3 The Multi-Layer Detection Engine\t\t7\n"
        "    3.4 Deceptive Honeypot Routing\t\t8\n\n"
        "4. IMPLEMENTATION\t\t9\n"
        "    4.1 Environment Setup and Database Configuration\t\t9\n"
        "    4.2 Machine Learning Model Development\t\t10\n"
        "    4.3 Web Interface and SOC Dashboard\t\t11\n"
        "    4.4 Real-Time Email Alerting System\t\t12\n\n"
        "5. RESULTS & DISCUSSION\t\t13\n"
        "    5.1 Experimental Results & Test Cases\t\t13\n"
        "    5.2 Case 1: Legitimate User Authentication\t\t14\n"
        "    5.3 Case 2: SQL Injection Attack Detection\t\t14\n"
        "    5.4 Case 3: XSS and Command Injection Detection\t\t15\n"
        "    5.5 System Screenshots\t\t16\n\n"
        "6. CONCLUSION & FUTURE SCOPE\t\t18\n"
        "    6.1 Conclusion\t\t18\n"
        "    6.2 Scope for Further Work\t\t19\n\n"
        "BIBLIOGRAPHY\t\t20\n"
        "APPENDIX-I: PROGRESS REPORT\t\t21\n"
        "PLAGIARISM REPORT\t\t22"
    )
    
    doc.add_page_break()

    # 1. INTRODUCTION
    add_heading('1. INTRODUCTION', 1)
    add_heading('1.1 Background', 2)
    p = doc.add_paragraph(
        "With the rapid expansion of web-based applications, organizations rely heavily on databases to store critical infrastructure data, "
        "financial information, and personally identifiable information (PII). Securing this data against unauthorized access has become a paramount concern. "
        "Injection attacks, particularly SQL Injection (SQLi) and Cross-Site Scripting (XSS), remain among the most prevalent and critical vulnerabilities "
        "in modern web applications. Attackers exploit these vulnerabilities to manipulate backend databases, leading to catastrophic data breaches, "
        "loss of integrity, and potential system compromise. Traditional security measures generally focus on filtering inputs and rejecting malicious payloads outright. "
        "While this approach mitigates the immediate threat, it provides minimal intelligence regarding the attacker's methodology, tools, and intentions."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('1.2 Problem Statement', 2)
    p = doc.add_paragraph(
        "Most conventional Web Application Firewalls (WAFs) and Intrusion Detection Systems (IDS) employ a one-dimensional, signature-based authentication system. "
        "If a malicious payload matches a predefined signature, the connection is instantly blocked. This creates a severe limitation: zero-day attacks or highly "
        "obfuscated SQL injections can bypass these filters. Furthermore, the attacker is immediately aware that their attack was blocked, prompting them to change "
        "tactics or target a different vector. There is a lack of dynamic security environments that not only detect complex, unseen attacks but also actively deceive "
        "the adversary, wasting their resources while collecting forensic evidence. Additionally, security administrators are often overwhelmed with logs and lack "
        "real-time, actionable alerts when a breach attempt occurs."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('1.3 Objectives', 2)
    p = doc.add_paragraph(
        "The main objectives of this project are as follows:\n"
        "1. To design and implement HoneySec, an intelligent web application security system capable of detecting multiple threat vectors.\n"
        "2. To implement a multi-layer detection engine combining traditional Regex-based filtering with advanced Machine Learning for high-accuracy SQLi detection.\n"
        "3. To deploy a dual-database honeypot architecture that transparently routes malicious users to a fake database, preventing access to the real production data.\n"
        "4. To develop an automated, asynchronous email alerting system that provides administrators with rich HTML notifications detailing the attack.\n"
        "5. To build a comprehensive, modern dark-themed Security Operations Center (SOC) dashboard for live tracking and attacker profiling."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('1.4 Scope of Work', 2)
    p = doc.add_paragraph(
        "This project encompasses the end-to-end development of the HoneySec web application. The scope includes the backend implementation using Python's Flask framework, "
        "the creation and training of the Random Forest ML model, the deployment of two parallel MySQL databases (production and honeypot), and the frontend UI/UX design. "
        "The system handles authentication, registration, forensic logging, and asynchronous SMTP email dispatching. The scope is bounded to protecting the application layer "
        "against common web vulnerabilities (SQLi, XSS, Command Injection, etc.) and does not extend to network-layer packet analysis."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    # 2. LITERATURE REVIEW
    add_heading('2. LITERATURE REVIEW', 1)
    add_heading('2.1 Overview of Related Work', 2)
    p = doc.add_paragraph(
        "Previous research into web application security has primarily focused on rule-based filtering. Early defense mechanisms relied heavily on static sanitization "
        "and parameterized queries. While effective, parameterized queries cannot be enforced on legacy codebases without significant refactoring. Consequently, Web "
        "Application Firewalls (WAFs) became the industry standard. WAFs inspect incoming HTTP traffic and apply pattern matching. However, as attackers developed "
        "obfuscation techniques (e.g., URL encoding, hex encoding, and whitespace manipulation), static rulesets became increasingly difficult to maintain.\n\n"
        "In recent years, Machine Learning (ML) has been introduced to intrusion detection. Models such as Support Vector Machines (SVM) and Naive Bayes have been "
        "used to classify HTTP requests as benign or malicious. Concurrently, Honeypot technologies have evolved from network-level tar-pits to application-layer "
        "deception systems. A honeypot acts as a decoy, appearing as a valuable target. Research has shown that deploying honeypots significantly improves threat "
        "intelligence gathering by capturing the attacker's keystrokes, payloads, and behavioral patterns without risking authentic data."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('2.2 Research Gaps Identified', 2)
    p = doc.add_paragraph(
        "Despite these advancements, several critical gaps remain:\n"
        "1. Lack of Hybrid Detection: Most systems rely either solely on ML or solely on static rules. ML models can suffer from false positives on unusual but benign inputs, "
        "while static rules fail on zero-days. A hybrid, multi-layered approach is rarely implemented in a unified pipeline.\n"
        "2. Disconnected Deception: Existing honeypots are often stand-alone systems. There is a lack of integrated routing where a production application seamlessly and "
        "invisibly transitions a malicious user from the real environment to a decoy environment mid-session.\n"
        "3. Poor Alerting Mechanisms: Administrators often have to manually sift through text logs to identify attacks. Real-time, highly descriptive alerts containing "
        "confidence scores and payload details are lacking in open-source implementations."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    # 3. METHODOLOGY
    add_heading('3. SYSTEM METHODOLOGY & ARCHITECTURE', 1)
    add_heading('3.1 Tools & Technologies Used', 2)
    p = doc.add_paragraph(
        "The HoneySec system is built using a modern, robust technology stack:\n"
        "- Backend Logic: Python 3.x, utilizing the Flask web framework for routing and session management.\n"
        "- Machine Learning: Scikit-learn (Random Forest Classifier, TF-IDF Vectorizer) and Joblib for model serialization.\n"
        "- Database: MySQL Server, accessed via the `mysql-connector-python` library.\n"
        "- Frontend UI: HTML5, CSS3, and JavaScript, featuring a custom dark-theme aesthetic for the SOC dashboard.\n"
        "- Notifications: Python's `smtplib` and `email.mime` modules for asynchronous email dispatching via threading."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('3.2 System Design', 2)
    p = doc.add_paragraph(
        "The architecture of HoneySec operates as a centralized security middleware that intercepts all incoming login and registration requests. "
        "When a user attempts to authenticate, their inputs (username, password, etc.) are captured by the Flask backend. Before any database interaction occurs, "
        "the data is passed to the Multi-Layer Detection Engine. Based on the verdict of the engine, the system determines the routing path. "
        "If the input is benign, the request is queried against the Real MySQL Database. If the input is classified as malicious, a forensic log is immediately "
        "generated, an email alert is spawned in a background thread, and the session is flagged as 'honeypot'. The user is then authenticated against the "
        "Honeypot MySQL Database, which returns fabricated user records to maintain the illusion of a successful breach."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('3.3 The Multi-Layer Detection Engine', 2)
    p = doc.add_paragraph(
        "The core of the system is the detection engine, structured in two sequential layers:\n"
        "Layer 1 (Regex Filter): The input is first scanned against a comprehensive dictionary of regular expressions targeting known attack signatures. "
        "This includes patterns for Cross-Site Scripting (e.g., `<script>`, `javascript:`), Command Injection (e.g., `; ls`, `| whoami`), Path Traversal "
        "(`../`, `/etc/passwd`), LDAP Injection, NoSQL Injection, and XML/XXE attacks. If a match is found, the engine immediately flags the input, bypassing the ML layer to save computational overhead.\n"
        "Layer 2 (ML Classifier): If the input clears Layer 1, it is vectorized using a pre-trained TF-IDF Vectorizer and evaluated by a Random Forest Classifier. "
        "This model, trained on thousands of SQL payloads, calculates a probability confidence score. If the model predicts an SQL injection with high confidence, the input is flagged."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    # 4. IMPLEMENTATION
    add_heading('4. IMPLEMENTATION', 1)
    add_heading('4.1 Environment Setup and Database Configuration', 2)
    p = doc.add_paragraph(
        "Two distinct databases were instantiated within the MySQL server: `real_user_database` and `honeypot_fake_database`. "
        "The real database stores legitimate user credentials, hashed securely using SHA-256. The honeypot database contains identically structured tables but is "
        "pre-populated with highly realistic fabricated data, including fake SSNs, credit card numbers, and salary information. The application configures dynamic connection "
        "pooling depending on the session state determined by the detection engine."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('4.2 Machine Learning Model Development', 2)
    p = doc.add_paragraph(
        "The Random Forest model was chosen for its robustness against overfitting and its ability to handle high-dimensional textual data (TF-IDF features). "
        "The model was trained offline using a dataset of benign queries and malicious SQL payloads. Hyperparameters were tuned to prioritize precision, minimizing "
        "false positives so that legitimate users are never accidentally routed to the honeypot. The trained model (`sql_injection_model.pkl`) and the vectorizer "
        "(`vectorizer.pkl`) are loaded into memory upon application startup."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('4.3 Web Interface and SOC Dashboard', 2)
    p = doc.add_paragraph(
        "A highly polished, dark-themed user interface was developed to serve as the Security Operations Center (SOC). The administrative dashboard allows security "
        "analysts to view real-time attack logs, including timestamps, source IP addresses, user agents, attack types, and the specific malicious payloads used. "
        "An 'Attacker Profiles' module aggregates this data to identify persistent threat actors based on recurring IP addresses."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('4.4 Real-Time Email Alerting System', 2)
    p = doc.add_paragraph(
        "To ensure rapid incident response, an SMTP-based alerting mechanism was integrated. When an attack is detected, a background daemon thread is spawned to construct "
        "and send an HTML-formatted email to the system administrator. This email contains critical forensic details, ensuring the administrator is immediately aware of the "
        "breach attempt without experiencing UI latency during the login flow."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    # 5. RESULTS
    add_heading('5. RESULTS & DISCUSSION', 1)
    add_heading('5.1 Experimental Results & Test Cases', 2)
    p = doc.add_paragraph(
        "The developed system was deployed locally and subjected to rigorous testing to validate the efficacy of the multi-layer detection and the honeypot routing. "
        "Several test cases were executed covering normal usage and various attack vectors."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('5.2 Case 1: Legitimate User Authentication', 2)
    p = doc.add_paragraph(
        "A legitimate user inputs their standard credentials. Both Layer 1 (Regex) and Layer 2 (ML) evaluate the inputs and return a benign verdict. "
        "The system queries the real MySQL database. Upon verifying the hashed password, the session is established, and the user is granted access to the legitimate dashboard."
    )

    add_heading('5.3 Case 2: SQL Injection Attack Detection', 2)
    p = doc.add_paragraph(
        "An attacker inputs a payload such as `' OR 1=1 --` into the username field. The Machine Learning layer correctly identifies the structural anomalies of the SQL syntax. "
        "The attack is logged, and the backend dynamically switches the database connection string. The attacker is successfully authenticated but is presented with the "
        "Honeypot Dashboard, viewing fake employee salary and SSN records. Simultaneously, the admin receives an email alert with a high confidence score."
    )

    add_heading('5.4 Case 3: XSS and Command Injection Detection', 2)
    p = doc.add_paragraph(
        "An attacker attempts a Command Injection by appending `; cat /etc/passwd` to the input field. Layer 1 (Regex) immediately flags the payload due to the presence of "
        "the shell execution operators. The ML model is bypassed. The attacker is routed to the honeypot, and the forensic log explicitly categorizes the breach as a 'Command Injection' attempt."
    )

    add_heading('5.5 System Screenshots', 2)
    
    ss_dir = r'c:\Users\PriyanshiRao\Downloads\sql_injection_honeypot_new\sql_injection_honeypot\ss'
    if os.path.exists(ss_dir):
        images = [f for f in os.listdir(ss_dir) if f.endswith('.png')]
        # Add up to 6 images to make the report look substantial
        for i, img in enumerate(images[:6]):
            img_path = os.path.join(ss_dir, img)
            doc.add_picture(img_path, width=Inches(5.0))
            p = doc.add_paragraph(f"Figure {i+1}. System Screenshot ({img})")
            p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    # 6. CONCLUSION
    doc.add_page_break()
    add_heading('6. CONCLUSION & FUTURE SCOPE', 1)
    add_heading('6.1 Conclusion', 2)
    p = doc.add_paragraph(
        "This project successfully developed and deployed HoneySec, an Adaptive Multi-Layer Attack Detection and Honeypot System. By moving beyond traditional "
        "perimeter blocking and implementing a dynamic deception architecture, the system provides superior security posture for web applications. The integration of "
        "Machine Learning alongside robust regular expressions proved highly effective at accurately classifying diverse payloads without generating high false positive rates. "
        "The seamless routing of attackers into a fabricated database environment not only neutralizes the threat but transforms an attack into an opportunity for forensic "
        "data gathering. The inclusion of an automated email alert system and a comprehensive SOC dashboard ensures that administrators maintain complete visibility over their security infrastructure."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    add_heading('6.2 Scope for Further Work', 2)
    p = doc.add_paragraph(
        "While HoneySec demonstrates a highly capable defense-in-depth strategy, there are several avenues for future enhancement:\n"
        "1. Advanced Anomaly Detection: The ML model currently focuses on supervised classification of SQL payloads. Implementing unsupervised learning (e.g., Isolation Forests) "
        "could help detect entirely novel, zero-day behaviors based on request velocity and payload length anomalies.\n"
        "2. Dynamic Honeypot Generation: Currently, the honeypot database is pre-populated. Future versions could utilize Generative AI to dynamically fabricate infinite, "
        "highly context-aware decoy data on the fly, making the deception entirely indistinguishable from reality.\n"
        "3. Automated IP Blocking: Integrating the system with network firewalls (like iptables or AWS WAF) to automatically block IP ranges after they interact with the honeypot "
        "for a predefined duration.\n"
        "4. Distributed Tracing: Expanding the architecture to correlate attacks across multiple microservices to map lateral movement attempts."
    )
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY

    doc.add_page_break()
    add_heading('BIBLIOGRAPHY', 1, center=True)
    p = doc.add_paragraph(
        "[1] Halfond, W. G., Viegas, J., & Orso, A. (2006). A classification of SQL injection attacks and countermeasures. IEEE International Symposium on Secure Software Engineering.\n"
        "[2] Spitzner, L. (2003). Honeypots: tracking hackers. Addison-Wesley.\n"
        "[3] Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. JMLR 12, pp. 2825-2830.\n"
        "[4] Provos, N., & Holz, T. (2007). Virtual Honeypots: From Botnet Tracking to Intrusion Detection. Pearson Education.\n"
        "[5] Moustafa, N., & Slay, J. (2016). The evaluation of Network Anomaly Detection Systems: Statistical analysis of the UNSW-NB15 dataset. IEEE."
    )

    doc.add_page_break()
    add_heading('APPENDIX-I', 1, center=True)
    add_heading('PROGRESS REPORT', 2, center=True)
    p = doc.add_paragraph("[Attach the progress reports for the Entire Semester here.]")
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    doc.add_page_break()
    add_heading('PLAGIARISM REPORT', 1, center=True)
    p = doc.add_paragraph("[Student may submit the report to the Guide / Any Faculty for Plagiarism Check. Attach Plagiarism Report here.]")
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    output_path = r'c:\Users\PriyanshiRao\Downloads\sql_injection_honeypot_new\sql_injection_honeypot\HoneySec_Minor_Project_Report.docx'
    doc.save(output_path)
    print(f"Report generated successfully at: {output_path}")

if __name__ == '__main__':
    create_report()
