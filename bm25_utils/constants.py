# Information Retrieval Project - constants.py

"""
Constants used throughout the project
(e.g. regex patterns, stopwords, skill mapping for NLP entity-mapping)
"""

# Imports
import regex as re

# REGEX PATTERNS
URL_RE = re.compile(r"(https?://\S+|www\.\S+)", re.I)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
PHONE_RE = re.compile(r"(?<!\w)(?:\+?1[\s.-]?)?(?:\(\d{3}\)|\d{3})[\s.-]?\d{3}[\s.-]?\d{4}(?!\w)")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0000FE0F\U0000200D]+")
TOKEN_RE = re.compile(r"[a-z][a-z0-9]*")

# COMMON PATTERNS
PROTECTED = [(re.compile(p), r) for p, r in [
    (r"(?<![a-z0-9])c\+\+", " cplusplus "),
    (r"(?<![a-z0-9])c#", " csharp "),
    (r"(?<![a-z0-9])f#", " fsharp "),
    (r"\.net\b", " dotnet "),
    (r"\b([a-z0-9]+)\.js\b", r" \1js "),
    (r"\bci\s*/\s*cd\b", " cicd "),
    (r"\btcp\s*/\s*ip\b", " tcpip "),
    (r"\bfp\s*&\s*a\b", " fpa "),
    (r"\bp\s*&\s*l\b", " pnl "),
    (r"\bm\s*&\s*a\b", " mna "),
]]

# RESUME STOPWORDS
RESUME_STOPWORDS = {
    # placeholders / section headers that appear in nearly every resume
    "company", "name", "city", "state", "summary", "highlights", "experience", "skills", "skill",
    "education", "accomplishments", "qualifications", "responsibilities", "professional",
    "objective", "profile", "career", "overview", "present", "current", "history",
    # dates
    "january", "february", "march", "april", "may", "june", "july", "august", "september",
    "october", "november", "december", "jan", "feb", "mar", "apr", "jun", "jul", "aug",
    "sep", "sept", "oct", "nov", "dec", "month", "year", "date",
    # filler
    "including", "include", "various", "well", "using", "use", "used", "ability", "able",
    "strong", "excellent", "good", "responsible", "etc", "per", "also", "within", "across",
    # company suffixes
    "inc", "llc", "ltd", "corp", "co",
}

# JOB POSTING STOPWORDS
JOB_POSTING_STOPWORDS = {
    "job", "position", "role", "candidate", "applicant", "apply", "join", "seeking", "looking",
    "opportunity", "equal", "employer", "requirement", "require", "preferred", "plus", "minimum",
    "must", "will", "new", "help", "provide", "ensure", "team", "work"
}

# ENTITY LABELS
ENTITY_LABELS = ("SKILL", "CERT", "DEGREE", "JOB_TITLE")

# DATE RANGES
DATE_TOKEN = (
    r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|"
    r"sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?\s+\d{4}"
    r"|\d{1,2}[/-]\d{4}|\d{4}|present|current|now"
)
DATE_RANGE_RE = re.compile(
    rf"(?<!\w)({DATE_TOKEN})\s*(?:-|–|—|to|through|until)\s*({DATE_TOKEN})(?!\w)", re.I
)

# BM25 WEIGHTS
LATEST_TITLE_BOOST = 1
CERT_WEIGHT = 2

# SKILLS MAPPING
SKILLS = {
 "IT": {
  "Python": [], "Java": [], "JavaScript": ["js"], "TypeScript": [], "C++": [], "C#": [], ".NET": ["dotnet", "asp.net"],
  "SQL": ["t-sql", "pl/sql", "plsql"], "MySQL": [], "PostgreSQL": ["postgres"], "SQL Server": ["ms sql", "mssql"],
  "MongoDB": [], "HTML": ["html5"], "CSS": ["css3"], "React": ["react.js", "reactjs"], "Angular": [], "Node.js": ["nodejs"],
  "PHP": [], "Bash": ["shell scripting"], "PowerShell": [], "AWS": ["amazon web services"], "Azure": ["microsoft azure"],
  "GCP": ["google cloud"], "Docker": [], "Kubernetes": [], "Jenkins": [], "Git": ["github", "gitlab"], "Terraform": [],
  "Ansible": [], "CI/CD": ["ci cd"], "Linux": ["unix"], "Windows Server": [], "Active Directory": [], "VMware": [],
  "TCP/IP": [], "DNS": [], "DHCP": [], "VPN": [], "Cisco": [], "Firewall": ["firewalls"],
  "Network Security": [], "Cybersecurity": ["cyber security", "information security"],
  "Help Desk": ["helpdesk", "service desk", "technical support"], "ITIL": [], "ServiceNow": [],
  "Incident Management": [], "System Administration": ["systems administration", "sysadmin"],
  "Database Administration": [], "Software Development": [], "DevOps": [], "REST API": ["restful", "rest apis"],
  "Microservices": [], "Selenium": [], "Jira": [], "Agile": [], "Scrum": [], "ETL": [], "Data Warehouse": ["data warehousing"],
  "Hadoop": [], "Spark": ["pyspark"],
  "Tableau": [], "Power BI": ["powerbi"], "Disaster Recovery": [], "Troubleshooting": [],
 },
 "Data Science": {
  "Pandas": [], "NumPy": ["numpy"], "SciPy": [], "scikit-learn": ["sklearn"], "TensorFlow": [],
  "PyTorch": [], "Keras": [], "R Programming": ["r language"], "Jupyter": ["jupyter notebook"],
  "Machine Learning": [], "Data Analysis": ["data analytics"], "Statistics": ["statistical analysis"],
  "Data Mining": [], "Deep Learning": [], "Feature Engineering": [],
  "Natural Language Processing": ["nlp"], "Computer Vision": [], "Model Evaluation": [], "XGBoost": [],
  "MLOps": [], "A/B Testing": ["ab testing"],
 },
 "Finance": {
  "Financial Analysis": [], "Financial Modeling": ["financial models"], "Budgeting": ["budget management", "budget preparation"],
  "Forecasting": [], "Variance Analysis": [], "Accounts Payable": [], "Accounts Receivable": [], "General Ledger": [],
  "Reconciliation": ["reconciliations", "bank reconciliation"], "Month-End Close": ["month end close", "month-end", "month end"],
  "Financial Reporting": [], "Financial Statements": [], "GAAP": [], "IFRS": [], "SOX": ["sarbanes-oxley", "sarbanes oxley"],
  "Audit": ["audits", "auditing", "internal audit"], "Tax Preparation": [], "Tax Compliance": [], "Cost Accounting": [],
  "Cash Flow": [], "Treasury": [], "Risk Management": [], "Credit Analysis": [], "Underwriting": [], "Portfolio Management": [],
  "Investment Banking": [], "Valuation": [], "M&A": ["mergers and acquisitions"], "FP&A": ["financial planning and analysis"],
  "Accounting": [], "Bookkeeping": [], "QuickBooks": [], "SAP": [], "Hyperion": [], "Bloomberg": [], "Financial Planning": [],
  "Compliance": [], "AML": ["anti-money laundering"], "KYC": [], "Payroll Processing": [],
 },
 "HR": {
  "Recruiting": ["recruitment", "talent acquisition"], "Onboarding": [], "Employee Relations": [], "Benefits Administration": [],
  "Payroll": [], "HRIS": [], "Workday": [], "ADP": [], "PeopleSoft": [], "Performance Management": [], "Compensation": ["compensation and benefits"],
  "Training and Development": ["learning and development"], "Employee Engagement": [], "Workforce Planning": [], "Labor Relations": [],
  "FMLA": [], "EEO": [], "Applicant Tracking System": ["ats"], "Succession Planning": [], "Talent Management": [],
  "Diversity and Inclusion": [], "Conflict Resolution": [], "Employee Retention": [], "Workers Compensation": ["workers' compensation"],
  "OSHA": [], "I-9": [], "Background Checks": [], "HR Policies": [], "Job Descriptions": [],
 },
 "Consulting": {
  "Project Management": [], "Stakeholder Management": [], "Change Management": [], "Business Analysis": [],
  "Requirements Gathering": [], "Process Improvement": [], "Six Sigma": [], "Lean": ["lean manufacturing"],
  "Strategic Planning": [], "Business Development": [], "Client Relationship Management": [], "Market Research": [],
  "Gap Analysis": [], "Root Cause Analysis": [], "Business Process Reengineering": [], "SWOT Analysis": [],
  "Due Diligence": [], "PMO": [], "Salesforce": [], "SharePoint": [], "Data Visualization": [], "Proposal Development": [],
  "Vendor Management": [], "Risk Assessment": [], "Cost Reduction": [], "KPI": ["kpis"], "ROI": [],
 },
 "General": {
  "Excel": ["microsoft excel", "ms excel"], "Microsoft Office": ["ms office", "office suite"], "PowerPoint": [],
  "Outlook": [], "Microsoft Access": [], "VLOOKUP": [], "Pivot Tables": ["pivot table"], "Customer Service": [],
  "Team Leadership": ["team management"], "Problem Solving": [], "Data Entry": [],
 },
}

# CERTIFICATIONS & DEGREES
CERTS = {
 "CPA": [], "CFA": [], "CMA": [], "FRM": [], "PMP": [], "SHRM-CP": [], "SHRM-SCP": [], "PHR": [], "SPHR": [],
 "CISSP": [], "CISM": [], "CISA": [], "CCNA": [], "CCNP": [], "CompTIA A+": ["a+ certified"], "Network+": [], "Security+": [],
 "MCSE": [], "AWS Certified": [], "Six Sigma Green Belt": ["green belt"], "Six Sigma Black Belt": ["black belt"],
 "Certified Scrum Master": ["csm"], "Series 7": [], "Series 63": [],
}
DEGREES = {
 "Bachelor": ["bachelor of science", "bachelor of arts", "bachelor's", "bachelors", "b.s.", "b.a.", "bachelor"],
 "Master": ["master of science", "master of arts", "master's", "masters", "m.s.", "m.a."],
 "MBA": ["master of business administration"],
 "PhD": ["ph.d.", "doctorate", "doctor of philosophy"],
 "Associate Degree": ["associate of arts", "associate of science", "associate's degree"],
 "High School Diploma": ["ged"],
}

# POTENTIAL JOB TITLES
JOB_TITLES = {
    "Financial Analyst": ["finance analyst", "senior financial analyst"],
    "Accountant": ["staff accountant", "senior accountant", "accounting specialist"],
    "Financial Manager": ["finance manager", "accounting manager"],
    "Auditor": ["internal auditor", "external auditor"],
    "Bookkeeper": [],
    "Tax Accountant": ["tax analyst"],
    "Credit Analyst": [],
    "Software Engineer": ["software developer", "application developer"],
    "Systems Administrator": ["system administrator", "systems admin"],
    "Network Engineer": ["network administrator"],
    "Data Analyst": ["business data analyst"],
    "Data Scientist": [],
    "IT Support Specialist": ["technical support specialist", "help desk specialist"],
    "Help Desk Technician": ["it support technician", "desktop support technician"],
    "Web Developer": [],
    "DevOps Engineer": ["devops developer"],
    "Database Administrator": ["database developer"],
    "Cybersecurity Analyst": ["information security analyst", "security analyst"],
    "IT Manager": ["information technology manager"],
    "HR Manager": ["human resources manager"],
    "HR Generalist": ["human resources generalist"],
    "Recruiter": ["corporate recruiter", "technical recruiter"],
    "Talent Acquisition Specialist": ["talent acquisition recruiter"],
    "HR Coordinator": ["human resources coordinator"],
    "Benefits Administrator": ["benefits specialist"],
    "HR Business Partner": ["human resources business partner"],
    "Project Manager": ["senior project manager", "technical project manager"],
    "Business Analyst": ["senior business analyst", "business systems analyst"],
    "Management Consultant": ["business consultant", "strategy consultant"],
    "Business Development Manager": ["business development specialist"],
    "Marketing Manager": ["marketing specialist", "marketing coordinator"],
    "Sales Manager": ["sales representative", "account executive"],
    "Operations Manager": ["operations specialist", "operations coordinator"],
}