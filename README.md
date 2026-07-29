# Cloud-Vault: Cloud-Native Financial Ledger Dashboard

![Python](https://img.shields.io/badge/Language-Python%203.x-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL%2016-4169E1?logo=postgresql&logoColor=white)
![AWS RDS](https://img.shields.io/badge/Cloud-AWS%20RDS%20GP3-FF9900?logo=amazon-aws&logoColor=white)
![Security](https://img.shields.io/badge/Security-VPC%20%26%20Security%20Groups-red?logo=amazonec2&logoColor=white)
![Linux](https://img.shields.io/badge/OS-Linux%20%2F%20POSIX-lightgrey?logo=linux&logoColor=black)

Cloud-Vault is a high-performance, secure financial dashboard blueprint designed to log, track, and analyze transactional data using a decoupled cloud storage solution (AWS RDS PostgreSQL) coupled with Python application interfaces.

---

## 🗺️ System Architecture & Connection Flow

Understanding how local software components interface with the AWS Cloud:

```text
[ LOCAL MACHINE / COMPUTER ]                 [ AWS CLOUD - ap-south-1 (Mumbai) ]
│                                            │
├── database_connector.py ───────────────────┼──► [ AWS RDS PostgreSQL Engine ]
├── database_schema.py   ─(Port 5432)────────┼──►   └── Database: postgres
│                                            │        └── Table: transactions
└── .env (Secrets)                           │
      ├── DB_HOST ───────────────────────────┼──► Endpoint: xxx.rds.amazonaws.com
      ├── DB_USER ───────────────────────────┼──► Master Username
      └── DB_PASSWORD ───────────────────────┼──► Master Password
                                             │
                                             └── [ VPC Security Group ]
                                                  └── Inbound Rule: Allow Port 5432
                                                      strictly from your IP
```

## 🏗️ Cloud Infrastructure Specification
The core cloud tier is designed on Amazon Web Services (AWS) using Least-Privilege Security Access:

- Compute & Storage Engine: AWS RDS PostgreSQL (v16+) on db.t3.micro burstable instance.

- Volume Architecture: Provisioned with 20 GiB GP3 SSD (3,000 IOPS floor, 125 MiB/s baseline throughput).

- Network & Security Matrix:

    - Multi-AZ regional alignment (ap-south-1 Mumbai).

    - Inbound VPC Security Group strictly whitelisting Port 5432 to the developer's public IP address.

Deletion Protection and automated 3:00 AM system maintenance windows enabled.

## 🛠️ Complete Setup Guide: Cloud & Code Configuration
Follow these exact steps to connect a local workspace to an active AWS database.

Step 1: AWS Console Configuration (Cloud Side)

1. Create Database: Navigate to AWS RDS Console → Select PostgreSQL → Choose Free Tier (db.t3.micro).

2. Configure Credentials: Set a Master Username (e.g., postgres) and password.

3. Set Firewall Rule: In AWS EC2 Security Groups, edit Inbound Rules for Port 5432 and set source to My IP.

4. Copy Endpoint: Copy your RDS database endpoint URL from the RDS Connectivity tab.

Step 2: Local Project Workspace Setup
Clone this repository and set up the directory structure:

```Bash
git clone [https://github.com/Prabhakarrayal/cloud-vault.git](https://github.com/Prabhakarrayal/cloud-vault.git)
cd cloud-vault
```

Repository Structure:

```Plaintext
cloud-vault/
├── .env                  # Local database credentials (GIT-IGNORED)
├── .gitignore            # Security filter to prevent credential leaks
├── requirements.txt      # Python dependencies
├── database_connector.py # Connection health check script
├── database_schema.py    # DDL Table initialization script
└── README.md             # System documentation
```
Step 3: Environment Variable Configuration
Create a .env file in the root cloud-vault/ directory and replace the placeholders with your actual AWS RDS details:

Code snippet
```
DB_HOST=your-aws-rds-endpoint.ap-south-1.rds.amazonaws.com
DB_NAME=postgres
DB_USER=your_aws_master_username
DB_PASSWORD=your_aws_master_password
DB_PORT=5432
```
Step 4: Runtime Dependency Injection
Install the required database adapters and environment parsers:

```Bash
pip install -r requirements.txt
```
Step 5: Test Connection & Provision Schema

1. Validate network access to AWS RDS:

```Bash
python database_connector.py
```
2. Provision the relational transactions table in PostgreSQL:

```Bash
python database_schema.py
```
---

## 🧪 Execution & Output Verification

Follow this exact sequence to run the pipeline scripts and verify cloud database synchronization.

### 1. Run Connection Health Check
Verify the network link between your local environment and the AWS RDS instance:

```bash
python database_connector.py
```
Expected Terminal Output:
```Plaintext🔄 Testing connection to AWS RDS PostgreSQL...
⚡ SUCCESS: Connected to AWS RDS PostgreSQL successfully!
🔒 Connection closed safely.
```
### 2. Run Database Schema Provisioning
Execute the DDL script to construct the transactions table in AWS:
```Bash
python database_schema.py
```
Expected Terminal Output:
```Plaintext
🔄 Connecting to Cloud-Vault AWS RDS Engine...
⚡ Executing Schema DDL: Creating 'transactions' table...
✨ SUCCESS! Relational table 'transactions' provisioned successfully!
🔒 Connection safely closed.
```
### 🚨 Troubleshooting Common Connection Failures
If execution fails, verify the following configuration checkpoints:

| Error / Symptom | Likely Cause | Solution |
| :--- | :--- | :--- |
| `psycopg2.OperationalError: timeout expired` | Security Group Firewall blocking Port 5432 | Go to AWS EC2 Security Groups → Edit Inbound Rules → Set Port 5432 source to **My IP**. |
| `FATAL: password authentication failed` | Wrong credentials in `.env` | Double-check `DB_USER` and `DB_PASSWORD` in your local `.env` file. |
| `could not translate host name` | Invalid RDS Endpoint string | Verify `DB_HOST` in `.env` matches your AWS RDS Endpoint URL without `https://` prefixes. |

## 📈 Project Progress & Roadmap
- [x] Provision high-performance AWS RDS GP3 Engine.

- [x] Configure Least-Privilege Network Firewalls (VPC Security Groups).

- [x] Establish local-to-cloud Python execution bridge (database_connector.py).

- [x] Initialize core schema relational tables (database_schema.py).

- [ ] Build basic CRUD pipeline interfaces for secure financial logging.

- [ ] Implement psycopg2.pool Connection Pooling for concurrent request handling.

- [ ] Convert manual AWS setup into declarative Infrastructure-as-Code (Terraform).


## 👤 Author & Maintainer

**Prabhakar Rayal**

B.Tech CSE | Graphic Era Hill University  
📍 Rishikesh, Uttarakhand, India  

[GitHub Profile](https://github.com/Prabhakarrayal), 

[LinkedIn Profile](https://in.linkedin.com/in/prabhakar-rayal-6639682), 

[Naukari Profile](https://www.naukri.com/mnjuser/profile?id=&altresid)

## ⭐ Support

If this project helped you learn about AWS or Bash, please Star ⭐ this repository!
