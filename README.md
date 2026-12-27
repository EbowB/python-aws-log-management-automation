# Python AWS Linux Log Management Automation

An automated Linux log archival and storage optimization solution built with Python, AWS S3, Boto3 and GitHub Actions.

## Project Overview

This project automates the management of rotated Linux system logs by compressing eligible log files, securely archiving them in Amazon S3, verifying successful uploads, and removing redundant local copies only after successful verification.

The solution aims to reduce local disk consumption, optimize log storage, and improve operational reliability through automation.

## Architecture

- **Python:** Core application and archival logic.
- **Boto3:** AWS service integration.
- **Amazon EC2:** Linux application runtime.
- **Amazon S3:** Secure log archive storage.
- **AWS IAM:** Least-privilege access using EC2 instance roles.
- **GitHub Actions:** Continuous integration and deployment.
- **AWS Systems Manager:** Secure application deployment.
- **Amazon CloudWatch:** Operational logging and monitoring.
- **systemd:** Scheduled application execution.

## Current Capabilities

- Discover eligible rotated Linux log files.
- Compress logs using Gzip.
- Verify compressed archive integrity.
- Upload archives to Amazon S3.
- Verify uploaded object size and checksum metadata.
- Remove local originals only after successful upload verification.
- Report compression savings and archival results.
- Authenticate to AWS through an EC2 instance role.

## Security Considerations

- No hardcoded AWS access keys in application code.
- EC2 instance profile authentication.
- Restricted S3 permissions.
- S3 Block Public Access.
- Server-side encryption.
- Local originals retained when uploads fail.

## Project Status

Core archival functionality and EC2 IAM authentication have been tested using synthetic log files.

Automated testing, CI/CD deployment, scheduled execution, and CloudWatch monitoring are planned enhancements.

## Repository Structure

```text
.
├── config/
├── iam/
├── src/
│   └── log_archiver/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Disclaimer

This project is developed for learning and demonstration purposes. Production deployment requires environment-specific configuration, testing, and appropriate log retention policies.
