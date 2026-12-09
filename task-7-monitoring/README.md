# Task 7: Monitoring and Reliability

## 1. Monitoring Architecture

AfyaLink uses Amazon CloudWatch for infrastructure monitoring and Amazon SNS for alert notifications.

**AWS Region:** ap-southeast-1

**Monitored EC2 instance:** i-054af6658f206abb8

## 2. CloudWatch Agent

The Amazon CloudWatch Agent was installed and configured on the Ubuntu EC2 instance.

The agent configuration collects:
- CPU utilisation
- Memory utilisation
- Disk utilisation

A custom CloudWatch namespace, `AfyaLink`, was configured.

The agent service was verified as running. However, metric publishing encountered an IAM AccessDenied error. This remains under investigation.

## 3. IAM Configuration

An EC2 IAM role was created:

`AfyaLinkCloudWatchRole`

The role was added to the instance profile:

`AfyaLinkCloudWatchProfile`

The AWS managed policy `CloudWatchAgentServerPolicy` was attached, and the instance profile association was verified.

## 4. Alerting and Notifications

An Amazon SNS topic was created:

`AfyaLink-SRE-Alerts`

The email subscription was confirmed.

The following CloudWatch alarms were configured:

| Alarm | Metric | Threshold |
|---|---|---|
| AfyaLink-High-CPU | CPUUtilization | Above 80% |
| AfyaLink-EC2-StatusCheck | StatusCheckFailed | Greater than or equal to 1 |

Both alarms are configured to send notifications through the SNS topic.

The CPU alarm initially reported INSUFFICIENT_DATA because sufficient metric data was not yet available.

## 5. Incident Response Procedure

When an alert is received:

1. Identify the affected EC2 instance and alarm.
2. Check the instance state and AWS status checks.
3. Review CloudWatch metrics and system logs.
4. Investigate application availability and system resource utilisation.
5. Restart the affected service if necessary.
6. Verify application health using the `/health` endpoint.
7. Document the incident, its cause and the corrective action.

## 6. Outstanding Work

The CloudWatch Agent currently encounters an AccessDenied error when publishing custom metrics.

Further IAM troubleshooting is required to restore metric publishing and verify CPU, memory and disk monitoring.

A CloudWatch dashboard and additional resource-specific alarms can be added after metric publishing is restored.

## 7. Conclusion

The AfyaLink monitoring foundation was established using Amazon CloudWatch, IAM and Amazon SNS. Infrastructure alerting was configured, while further work remains to complete custom metric publishing and dashboard visualisation.