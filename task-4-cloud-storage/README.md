# Task 4: Cloud Storage Configuration

## 1. Objective
Create and configure cloud storage, upload a file, implement appropriate access permissions, and retrieve the file using command-line tools.

## 2. Cloud Platform
- Provider: Amazon Web Services (AWS)
- Service: Amazon Simple Storage Service (Amazon S3)
- Region: Asia Pacific (Singapore)
- Region Code: ap-southeast-1
- Bucket: afyalink-storage-730335355786-9048

## 3. Implementation

### A. S3 Bucket Creation
Created an S3 bucket to store AfyaLink project files.

### B. Access Control
Configured all four S3 Block Public Access settings:
- BlockPublicAcls: true
- IgnorePublicAcls: true
- BlockPublicPolicy: true
- RestrictPublicBuckets: true

This prevents public access to the bucket.

### C. Encryption
Enabled server-side encryption using SSE-S3 with AES-256.

### D. File Upload
Created a fictional sample file named sample-record.txt and uploaded it using AWS CLI.

Command:
aws s3 cp .\storage\sample-record.txt s3://BUCKET_NAME/sample-record.txt

### E. File Retrieval
Downloaded the uploaded file using AWS CLI.

Command:
aws s3 cp s3://BUCKET_NAME/sample-record.txt .\retrieved\sample-record.txt

### F. Verification
Verified the downloaded file contents and checked:
- Successful file upload.
- Successful file retrieval.
- S3 public access restrictions.
- AES-256 encryption configuration.
- Bucket region.

## 4. Security Measures
- Blocked public access at bucket level.
- Enabled AES-256 server-side encryption.
- Used AWS CLI authentication rather than public access.

## 5. Results
Successfully created and configured an AWS S3 bucket, uploaded a sample file, and retrieved it using AWS CLI.

All implementation requirements were verified successfully.

## 6. Project Files
- storage/: Original sample file uploaded to S3.
- retrieved/: Downloaded copy retrieved from S3.
- screenshots/: Implementation evidence.

Note: The sample data is fictional and contains no actual patient information.
