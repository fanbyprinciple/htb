http://dev.huge-logistics.com

# Sanitised AWS S3 Exposure Notes

> **Security notice:** The original material contained live-looking AWS
> access keys and secret access keys, customer payment-card data, CVVs,
> names, usernames, passwords, IP addresses, and cloud account
> identifiers. Treat any real credentials as compromised: revoke or
> rotate them immediately. Do not publish the original transcript.

## 1. Target and S3 endpoints

``` text
http://<TARGET_DOMAIN>

https://s3.amazonaws.com/<S3_BUCKET>/static/
https://s3.amazonaws.com/<S3_BUCKET>/
```

## 2. Anonymous S3 enumeration

``` bash
aws s3 ls s3://<S3_BUCKET> --no-sign-request
```

Discovered prefixes and object:

``` text
PRE admin/
PRE migration-files/
PRE shared/
PRE static/
2023-10-16 13:00:47  5347 index.html
```

## 3. HTTP response

``` http
HTTP/1.1 403 Forbidden
x-amz-bucket-region: <AWS_REGION>
Server: AmazonS3
x-amz-request-id: <REDACTED>
x-amz-id-2: <REDACTED>
Content-Type: application/xml
```

## 4. AWS identity information

The original AWS account identifiers, IAM identity details and
credentials have been redacted.

``` bash
aws sts get-caller-identity
```

Sanitised response:

``` json
{
  "UserId": "<AWS_USER_ID>",
  "Account": "<AWS_ACCOUNT_ID>",
  "Arn": "arn:aws:iam::<AWS_ACCOUNT_ID>:user/<IAM_USERNAME>"
}
```

AWS CLI configuration:

``` text
AWS Access Key ID: <REDACTED>
AWS Secret Access Key: <REDACTED>
Default region: <AWS_REGION>
```

## 5. S3 bucket enumeration

### Admin prefix

``` bash
aws s3 ls s3://<S3_BUCKET>/admin/
```

Discovered objects:

``` text
flag.txt
website_transactions_export.csv
```

### Migration prefix

``` bash
aws s3 ls s3://<S3_BUCKET>/migration-files/
```

Discovered objects:

``` text
AWS Secrets Manager Migration - Discovery & Design.pdf
AWS Secrets Manager Migration - Implementation.pdf
migrate_secrets.ps1
test-export.xml
```

## 6. Sensitive CSV data --- removed

The original transaction export contained these fields:

  Field                Classification                          Treatment
  -------------------- --------------------------------------- -----------
  Network              Payment information                     Removed
  Credit card number   Financial / PCI data                    Removed
  CVV                  Sensitive payment authentication data   Removed
  Expiry date          Payment information                     Removed
  Cardholder name      Personally identifiable information     Removed
  Validation           Internal data                           Removed
  Username             Authentication information              Removed
  Password             Authentication secret                   Removed
  IP address           Infrastructure information              Removed

All customer records have been excluded rather than partially masked. No
card numbers, CVVs, passwords, names or IP addresses are reproduced in
this document.

## 7. Sanitised bucket policy

The following is a redacted representation of the policy observed during
testing. Resource names, account identifiers and IAM usernames have been
replaced.

``` json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicRead",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": [
        "arn:aws:s3:::<S3_BUCKET>/shared/*",
        "arn:aws:s3:::<S3_BUCKET>/index.html",
        "arn:aws:s3:::<S3_BUCKET>/static/*"
      ]
    },
    {
      "Sid": "ListBucketRootAndShared",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::<S3_BUCKET>"
    },
    {
      "Sid": "AllowAllExceptAdmin",
      "Effect": "Allow",
      "Principal": {
        "AWS": [
          "arn:aws:iam::<AWS_ACCOUNT_ID>:user/<USER_1>",
          "arn:aws:iam::<AWS_ACCOUNT_ID>:user/<USER_2>"
        ]
      },
      "Action": [
        "s3:Get*",
        "s3:List*"
      ],
      "Resource": [
        "arn:aws:s3:::<S3_BUCKET>",
        "arn:aws:s3:::<S3_BUCKET>/*"
      ]
    },
    {
      "Sid": "ExplicitDenyAdminAccess",
      "Effect": "Deny",
      "Principal": {
        "AWS": "arn:aws:iam::<AWS_ACCOUNT_ID>:user/<USER_1>"
      },
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::<S3_BUCKET>/admin/*"
    }
  ]
}
```

## 8. Security findings

1.  **Public S3 exposure:** Anonymous access permitted enumeration of
    certain bucket prefixes and retrieval of publicly accessible
    objects.
2.  **IAM permission misconfiguration:** An IAM principal had broad read
    and listing permissions, subject to an explicit deny for the admin
    prefix.
3.  **Sensitive data exposure:** A transaction export contained
    payment-card data, CVVs, customer names and plaintext passwords.
4.  **Secrets migration exposure:** The migration prefix contained AWS
    Secrets Manager migration documentation, scripts and an XML export.
5.  **Access-control behaviour:** The interaction between IAM
    permissions, bucket policies and explicit deny rules affected access
    to individual objects.
6.  **Credential exposure:** AWS credentials were present in the
    terminal configuration transcript.

## 9. Access-control observation

The explicit deny in the bucket policy explains why the tested IAM
principal initially received a 403 response when attempting to access
the admin prefix. The later successful download suggests that the
effective authorization context changed or a different credential set
was used.

This discrepancy should be verified against the exact credential context
and CloudTrail events before drawing a definitive conclusion.

## 10. Recommended remediation

For a real environment:

-   Revoke both exposed AWS access-key pairs and issue replacement
    credentials through an approved process.
-   Rotate credentials for affected IAM users and applications.
-   Revoke and reissue exposed application passwords.
-   Treat exposed CVVs as compromised payment authentication data and
    engage the payment processor or acquirer.
-   Remove public access to sensitive S3 objects.
-   Review S3 Block Public Access settings and bucket policies.
-   Audit CloudTrail for use of the exposed credentials.
-   Investigate access to the transaction export and migration files.
-   Remove plaintext secrets from migration scripts, exports and
    documentation.
-   Apply least-privilege IAM permissions and periodically review access
    policies.

------------------------------------------------------------------------

**Sanitisation note:** This document preserves the technical sequence
and security observations while replacing identifying values,
credentials, customer records and infrastructure identifiers. Verify the
resulting file before public release, particularly if the source
material contains additional embedded metadata or secrets.
