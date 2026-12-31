
<div align="center">

# 🛡️ NETWORK SECURITY SHIELD

### NSS — Network Security Assessment Platform ###

**An Integrated Platform for Network Security Assessment and Analysis.**

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/GUI-PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Cybersecurity](https://img.shields.io/badge/Domain-Cybersecurity-2563EB?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Development-orange?style=for-the-badge)

</div>

---

## About the Project

**Network Security Shield (NSS)** is a Python-based desktop application developed to bring network security assessment, monitoring, and analysis capabilities together in a unified graphical interface.

Built with Python and PySide6, the application provides multiple security-oriented modules designed to support network analysis, service inspection, security reporting, and network visualization.

NSS aims to provide a structured and accessible environment for network security research and authorized security assessment.

## Application Preview

<div align="center">
  <img src="Main_page.png" alt="Network Security Shield Main Interface" width="95%">
  <br>
  <em>Network Security Shield — Main Application Interface</em>
</div>

---

## Features

### 🔍 Network Scanner
- TCP-based network service scanning.
- Configurable targets and ports.
- Concurrent scanning operations.
- Service banner collection and analysis.
- Scan progress monitoring.
- Pause, resume, and stop controls.
- Result filtering and CSV export.

### 📊 SIEM Reporting
- Security event reporting.
- Structured report generation.
- HTML, CSV, and JSON export support.

### 🌐 Network Topology
- Graphical network topology visualization.
- Device and connection representation.
- Sample topology generation.
- JSON and HTML export capabilities.

### 🛡️ Threat Intelligence
- Threat intelligence interface.
- Threat-related information presentation.
- Security dashboard components.

*Some dashboard values are simulated and do not represent live threat intelligence feeds.*

### 📋 Compliance Assessment
- Compliance-oriented security information.
- Structured assessment interface.
- Security policy overview.

*This module does not provide formal compliance certification.*

### 🧠 Smart Security Advisor
- Security recommendations.
- Critical and proactive recommendation categories.
- Risk-oriented information presentation.

*Some recommendations and risk values are predefined or simulated.*

### 🤖 AI Assistant
- Integrated assistant interface.
- Security-related predefined responses.
- Interactive assistance experience.

*The current implementation does not use a fully autonomous AI model.*

### ⚙️ Authentication & Settings
- Application authentication interface.
- Security management components.
- Application configuration.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| PySide6 / Qt6 | Desktop GUI |
| Socket API | TCP network communication |
| ThreadPoolExecutor | Concurrent operations |
| QThread | Background task management |
| Cryptography | Encryption and password-related components |
| JSON | Structured data handling |
| CSV | Data export |
| HTML | Report generation |
| Qt Graphics View | Network topology visualization |

---

## Project Architecture

```text
                 NETWORK SECURITY SHIELD
                           |
                    Main Application
                           |
        +------------------+------------------+
        |                  |                  |
     Scanner          SIEM Reports        Topology
        |                  |                  |
   TCP Analysis        Reporting        Visualization
        |
   Banner Analysis

        +------------------+------------------+
        |                  |                  |
 Threat Intelligence   Compliance      Security Advisor
        |                  |                  |
   Threat Interface   Assessment UI   Recommendations

                           |
                      AI Assistant
                           |
                        Settings
```

---

## Installation

### Requirements

- Python 3.x
- pip
- Windows or Linux
- Required Python dependencies

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Network-Security-Shield.git
cd Network-Security-Shield
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

Run the main Python application file:

```bash
python main.py
```

*Adjust the command according to the actual source filename in the repository.*

---

## Current Limitations

- Scanning functionality currently focuses on TCP connections.
- Some threat intelligence information is simulated.
- Certain security recommendations are predefined.
- The assistant uses predefined response logic.
- Compliance functionality is simplified.
- Network topology includes sample and simulated data paths.

---

## Roadmap

- [ ] Improve network scanning capabilities.
- [ ] Expand security detection mechanisms.
- [ ] Improve SIEM reporting.
- [ ] Enhance network topology visualization.
- [ ] Integrate reliable threat intelligence sources.
- [ ] Expand compliance assessment capabilities.
- [ ] Improve authentication and application security.
- [ ] Refactor the codebase into a modular architecture.
- [ ] Expand automated testing.

---

## Responsible Use

Network Security Shield is designed for educational purposes, security research, and authorized network assessment.

Users must obtain appropriate permission before scanning or analyzing any network or system.

Unauthorized access, testing, or interference with systems is not supported.

---

## Development

Network Security Shield is an evolving project focused on combining network security assessment and analysis capabilities within a unified desktop application.

Continuous development aims to improve reliability, usability, maintainability, and the quality of security-related analysis.

---

<div align="center">

# 🛡️ NETWORK SECURITY SHIELD

**NSS**

*Smarter Network Security. Structured Analysis. Better Visibility.*

</div>
