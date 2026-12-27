# AWS Linux Log Archival & Cost Optimization Automation

A Python-based automation solution that discovers, compresses, and archives rotated Linux log files to Amazon S3. The project combines AWS infrastructure, secure access management, Linux administration, Python automation, and a GitHub Actions CI/CD pipeline for automated deployment to EC2.

## Project Overview

Managing Linux log files manually can consume valuable storage and administrative time. This project automates log archival by identifying rotated log files, compressing them, and transferring the resulting archives to Amazon S3.

It also implements an automated CI/CD workflow that tests, packages, and deploys application releases to an EC2 instance using GitHub Actions, AWS OIDC, S3, and AWS Systems Manager.

## Architecture
<img width="550" height="365" alt="image" src="https://github.com/user-attachments/assets/95af78ee-a6f8-48ae-b5d4-dce98391b9f1" />

**Technologies Used**

- **Cloud:** AWS EC2, Amazon S3, AWS IAM, AWS Systems Manager
- **Programming:** Python, Bash, Boto3, PyYAML
- **Operating System:** Ubuntu Linux
- **CI/CD:** GitHub Actions
- **Security:** IAM least privilege, GitHub OIDC, temporary AWS credentials
- **Version Control:** Git and GitHub

## Key Features & Implementation

### 1. Automated Log Archival
- Identifies rotated Linux log files based on configurable file patterns.
- Compresses eligible log files.
- Uploads compressed archives to Amazon S3 using Boto3.
- Supports removal of local source logs only after successful upload.

### 2. AWS Storage & Access Management
- Uses Amazon S3 for centralized log archive storage.
- Implements dedicated EC2 IAM roles and policies.
- Restricts S3 access to required bucket prefixes.
- Enables S3 versioning and server-side encryption.
- Blocks public access to the archive bucket.

### 3. Automated CI/CD Pipeline
Implemented with GitHub Actions:

- Python syntax validation.
- Ruff code quality checks.
- Automated tests using Pytest.
- Deployment package creation.
- Artifact upload to Amazon S3.
- Secure AWS authentication through GitHub OIDC.
- Remote EC2 deployment through AWS Systems Manager Run Command.

### 4. Release-Based EC2 Deployment
- Creates isolated application releases identified by Git commit SHA.
- Creates a dedicated Python virtual environment for each release.
- Preserves existing application configuration.
- Validates application imports and configuration before activation.
- Supports repeat-safe deployment of an already active release.

## Security Considerations

- No long-lived AWS access keys stored in GitHub.
- GitHub Actions assumes a dedicated AWS IAM role through OIDC.
- IAM permissions follow least-privilege principles.
- EC2 accesses AWS services through its attached instance profile.
- S3 public access is blocked.
- S3 server-side encryption is enabled.
- Application configuration containing environment-specific settings is excluded from deployment packages and source control.

## Deployment Workflow

The deployment process is triggered by a push to the `main` branch:

1. GitHub Actions checks out the repository.
2. Python validation and automated tests execute.
3. GitHub authenticates to AWS using OIDC.
4. The application is packaged and uploaded to S3.
5. AWS Systems Manager sends a deployment command to EC2.
6. EC2 downloads and extracts the deployment package.
7. Dependencies and application configuration are validated.
8. The new release is activated through an atomic symlink switch.

## Project Structure

```text
aws-log-archiver/
├── .github/
│   └── workflows/
│       └── cicd.yaml
├── config/
│   └── config.yaml
├── iam/
│   ├── ec2-trust-policy.json
│   ├── s3-archive-policy.json
│   ├── github-deploy-trust-policy.json
│   └── github-deploy-permissions.json
├── scripts/
│   └── deploy-ec2.sh
├── src/
│   └── log_archiver/
│       ├── archive.py
│       ├── compress.py
│       ├── main.py
│       └── upload_s3.py
├── tests/
│   ├── test_archive.py
│   └── test_compress.py
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Verified Project Outcomes

- Successfully implemented automated Linux log compression and S3 archival.
- Configured EC2 IAM roles for application-level AWS access.
- Implemented GitHub Actions authentication using AWS OIDC without static AWS access keys.
- Successfully executed automated Python validation and test stages.
- Successfully uploaded versioned deployment artifacts to Amazon S3.
- Successfully deployed application releases to EC2 through AWS Systems Manager.
- Verified that the active EC2 release directory matches the deployed Git commit SHA.

**Verified deployment commit:** `b80bc8eb3c2a6b6bbaa72e2eb863cd8c2155be81`

## Screenshots & Evidence

Some milestone screenshots added to show the implementation and successful execution of the project.

- EC2 instance and IAM role configuration.
<img width="1899" height="886" alt="image" src="https://github.com/user-attachments/assets/2fb1f29a-b2b4-4864-bdeb-5a80da9e30a7" />

<img width="823" height="804" alt="image" src="https://github.com/user-attachments/assets/17abedec-b535-466a-a03a-48bfbec6e671" />

- S3 bucket and archived objects.
<img width="928" height="517" alt="image" src="https://github.com/user-attachments/assets/cb813c9a-38c8-4d6d-a2bb-1aa6ed11d69d" />

  <img width="1407" height="448" alt="image" src="https://github.com/user-attachments/assets/d93f226e-0fef-4b67-9725-e3caeef04c02" />

- GitHub Actions successful pipeline.
 <img width="1900" height="946" alt="image" src="https://github.com/user-attachments/assets/14be0764-d678-4a5f-9e8b-5bf3a0e776d5" />

<img width="1881" height="907" alt="image" src="https://github.com/user-attachments/assets/c9cfc3e1-1bc0-4b54-bd84-f1aac645d30a" />

- AWS Systems Manager deployment execution.
<img width="1888" height="925" alt="image" src="https://github.com/user-attachments/assets/116b35bf-f482-418c-ac73-8295dffcd1e2" />

- Python application execution and archival results.
<img width="1407" height="448" alt="image" src="https://github.com/user-attachments/assets/67be1090-1868-4cde-a243-393c1619ed0c" />

<img width="865" height="339" alt="image" src="https://github.com/user-attachments/assets/46f6c1b3-4114-4dac-b2e4-912ce421559c" />


## Repository

[GitHub – AWS Linux Log Archival Automation](https://github.com/EbowB/python-aws-log-management-automation)

---

**Project Focus:** Cloud Infrastructure | AWS | Python Automation | Linux Administration | IAM Security | CI/CD | DevOps

## Author: Ebow Biney

## Disclaimer

This project is developed for learning and demonstration purposes. Production deployment requires environment-specific configuration, testing, and appropriate log retention policies.
