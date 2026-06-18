# 💰 AWS Cost Optimizer (EC2 Automation)

## 📌 Project Overview
This project helps to reduce AWS costs by automatically stopping unused EC2 instances using AWS Lambda and CloudWatch.

---

## 🚀 Services Used
- Amazon EC2
- AWS Lambda
- Amazon CloudWatch

---

## ⚙️ How It Works

1. CloudWatch triggers the Lambda function on a schedule.
2. Lambda checks EC2 instance usage.
3. If an instance is idle (low CPU usage), Lambda stops it.
4. This helps in saving AWS costs automatically.

---

## 🏗️ Architecture

![Architecture](images/architecture.png)

---

## 🖥️ EC2 Instance

![EC2](images/ec2.png)

- Virtual server in AWS
- Used for running applications
- Can be started/stopped to control cost

---

## ⚡ Lambda Function

![Lambda](images/lambda.png)

- Serverless compute service
- Runs code automatically
- Contains logic to check and stop EC2 instances

---

## ⏰ CloudWatch

![CloudWatch](images/cloudwatch.png)

- Monitoring and scheduling service
- Triggers Lambda function at fixed intervals

---

## 📸 Output 

![Logs](images/output.png)

- Shows execution logs of Lambda
- Helps in debugging and monitoring

---

## 💸 Cost Optimization

![Before](images/cost-before.png)

---

---

## 🎯 Key Benefits
- Automated EC2 management
- Reduced AWS cost
- No manual intervention needed
- Simple and efficient solution

---

## 📌 Conclusion
This project demonstrates how AWS services like Lambda and CloudWatch can be used together to optimize cloud costs effectively.