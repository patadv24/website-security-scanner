# 🛡️ Website Security Scanner

## 🎯 Project Overview

Website Security Scanner is a lightweight Python-based reconnaissance tool that analyzes publicly accessible information exposed by websites through HTTP responses.

It is designed for educational purposes to help students, developers, and cybersecurity enthusiasts understand how websites reveal server technologies, security headers, HTTPS configuration, and other metadata.


This project was built as part of my cybersecurity and Python learning journey with the goal of understanding how websites expose security-related information through HTTP.

---

## ✨ Features

- ✅ Detects HTTPS availability
- ✅ Measures website response time
- ✅ Displays HTTP status code
- ✅ Identifies web server technology
- ✅ Uses a local server database for server analysis
- ✅ Detects important HTTP security headers
- ✅ Explains the purpose of each detected/missing header
- ✅ Displays the risk level associated with each header
- ✅ Produces a clean terminal-based security report

---

## 📸 Sample Output


![Sample Output](assets/sample_output.png)

---

## 📂 Project Structure

```
Website-Security-Scanner/
│
├── assets/
│
├── webscan.py
├── server_database.json
├── security_headers.json
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/patadv24/Website-Security-Scanner.git
```

Move into the project

```bash
cd Website-Security-Scanner
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the scanner

```bash
python webscan.py
```

---

## 🧪 Example

```
Enter Website:

google.com
```

---

## 🔍 What the Scanner Checks

- HTTPS Support
- Response Time
- HTTP Status Code
- Server Technology
- Security Headers
- Header Purpose
- Risk Level

---

## ⚠️ Disclaimer

This project performs **passive reconnaissance only** by analyzing publicly available HTTP response data.

A missing security header **does not necessarily indicate an insecure website**. Large organizations often use reverse proxies, CDNs, load balancers, or custom security architectures that may intentionally omit or modify certain headers.

This tool should be considered an educational security assessment tool rather than a vulnerability scanner.

---

## 🚀 Future Improvements

- SSL Certificate Inspection
- DNS Lookup
- WHOIS Lookup
- Redirect Chain Analysis
- Security Recommendations
- Export Reports (PDF/JSON)
- Colorized Terminal Output

---

## 🛠️ Built With

- Python 3
- Requests Library
- JSON

---

## 📖 Learning Objectives

This project was created to practice:

- Python Programming
- HTTP Requests
- JSON Handling
- Functions and Modular Programming
- Error Handling
- Cybersecurity Fundamentals

---

## 📜 License

This project is licensed under the MIT License.

👨‍💻 Author
Advait Pathak
Cybersecurity • Networking • Python