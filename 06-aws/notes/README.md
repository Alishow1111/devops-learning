# 1. Introduction to AWS Global Infrastructure

## 1.1 AWS Regions

**AWS Regions** are geographical locations around the world where AWS operates its infrastructure.

AWS has regions across North America, Europe, Asia and Australia. Each region contains multiple Availability Zones (AZs), which consist of one or more data centres.

### 1. What Are AWS Regions?

AWS Regions are separate geographical areas identified by unique codes.

Examples:

- **us-east-1:** US East (N. Virginia).
- **us-east-2:** US East (Ohio).
- **eu-west-1:** Europe (Ireland).
- **eu-west-2:** Europe (London).
- **ap-southeast-1:** Asia Pacific (Singapore).

### 2. Why Are AWS Regions Important?

- **Redundancy:** Multiple Availability Zones help protect against infrastructure failures.
- **High Availability:** Applications can continue running if an Availability Zone fails, provided they are deployed across other zones.
- **Data Location:** Allows businesses to choose where their data is stored.
- **Performance:** Helps deploy applications closer to customers.

### 3. AWS Regional Services

Most AWS services and resources are region-specific.

For example:
- EC2 instances are launched in a selected region.
- S3 buckets are created in a selected region.

**Note:** Some AWS services are global, while others are regional or Availability Zone-specific.

### 4. Factors to Consider When Choosing an AWS Region

There are four main factors:

1. **Compliance:** Does the region meet legal requirements for storing and processing data?
2. **Proximity:** Is the region close to your customers? Closer regions generally provide lower latency.
3. **Service Availability:** Are the AWS services you need available in that region?
4. **Pricing:** AWS service prices can vary between regions, so compare costs before choosing.

### Key Takeaway

AWS Regions allow businesses to deploy applications and store data in geographical locations that suit their requirements.

**Remember:**

- **Region:** A geographical area containing multiple Availability Zones.
- **Availability Zone:** An isolated location within an AWS Region containing one or more data centres.
- **Latency:** The time it takes for data to travel between systems.
- **Region Code:** A unique identifier, such as `eu-west-2`.

**The Four Factors:** Compliance → Proximity → Service Availability → Pricing.

## 1.2 AWS Availability Zones (AZs)

**Availability Zones (AZs)** are separate locations within an AWS Region, each containing one or more data centres.

Most AWS Regions have multiple Availability Zones, typically between 3 and 6.

### 1. How Do Availability Zones Work?

Each AZ has its own independent:

- Power supply.
- Networking.
- Physical infrastructure.
- Connectivity.

For example, the **London Region (eu-west-2)** has three Availability Zones:

- eu-west-2a
- eu-west-2b
- eu-west-2c

Although physically separate, AZs are connected through high-bandwidth, low-latency networking, allowing them to communicate quickly.

### 2. Why Are Availability Zones Important?

- **High Availability:** Applications can continue running if one AZ fails.
- **Fault Tolerance:** Protects applications against infrastructure failures.
- **Redundancy:** Resources can be distributed across multiple AZs.
- **Disaster Recovery:** Reduces the impact of outages affecting individual locations.

### 3. Example

Imagine deploying an application across three Availability Zones.

If one AZ experiences an outage, the application can continue running using resources in the other two AZs.

This reduces downtime and improves reliability.

### Key Takeaway

Availability Zones provide an additional layer of protection by allowing applications to run across multiple physically separate locations within the same AWS Region.

**Remember:**

- **Region:** A geographical area containing multiple Availability Zones.
- **AZ:** An isolated location containing one or more data centres.
- **High Availability:** Keeping applications accessible even when failures occur.
- **Fault Tolerance:** Ensuring systems continue operating despite failures.

**Important:** Deploying resources across multiple AZs improves application availability and resilience.

## 1.3 AWS Points of Presence (Edge Locations)

**Edge Locations** are AWS locations around the world that store cached content closer to users to reduce latency and improve delivery speed.

### Key Benefits
- **Lower Latency:** Faster content delivery.
- **Better Performance:** Quicker website loading and video streaming.
- **Global Reach:** Deliver content worldwide.

### Example
Amazon CloudFront uses Edge Locations to deliver website content, videos and other files faster.

### Key Takeaway

**Remember:**
- **Regions:** Contain Availability Zones.
- **Availability Zones:** Contain one or more data centres.
- **Edge Locations:** Deliver cached content closer to users.

**Important:** Edge Locations improve content delivery by reducing the distance data needs to travel.

## 1.4 Tour of the AWS Console

The **AWS Management Console** is a web-based interface used to access, create and manage AWS services.

### 1. Global vs Regional Services

**Global Services:** Available worldwide and not tied to a specific region.

Examples:
- **IAM:** Manages users and permissions.
- **Route 53:** Managed DNS service.
- **CloudFront:** Content Delivery Network (CDN).
- **WAF:** Protects applications against web attacks.

**Regional Services:** Require you to select a specific AWS Region.

Examples:
- **EC2:** Virtual servers.
- **S3:** Cloud storage (buckets are created in a region).
- **Lambda:** Runs code without managing servers.

### Key Takeaway

- **Global Services:** Not tied to a specific AWS Region.
- **Regional Services:** Require a selected AWS Region.
- **AWS Console:** Central interface for managing AWS services and resources.

**Important:** Always check service availability in your chosen AWS Region before deploying resources.

# 2. AWS Identity and Access Management (IAM)

## 2.1 IAM Users & Groups

**IAM Users and Groups** are the building blocks of AWS access management. They help control who can access AWS resources and what permissions they have.

### 1. Root User

When you create an AWS account, a **Root User** is automatically created.

- Has full access to all AWS services and resources.
- Should only be used for important account-level tasks.
- Never share root credentials or use them for everyday activities.

**Important:** Protect your root account like a master key.

### 2. IAM Users

**IAM Users** represent individual people or applications that need access to AWS.

- Each user can have their own login credentials.
- Users can be assigned specific permissions.
- Access can be restricted depending on their responsibilities.

### 3. IAM Groups

**IAM Groups** allow you to organise users based on their roles or responsibilities.

For example:
- Developers
- Operations
- Auditors

Instead of assigning permissions individually, you can assign permissions to an entire group.

### 4. Important Rules

- Groups can contain users, but cannot contain other groups.
- A user does not have to belong to a group.
- A user can belong to multiple groups.
- Users can have permissions assigned directly or through groups.

### Key Takeaway

IAM Users and Groups help organisations manage AWS access securely and efficiently.

**Remember:**
- **Root User:** Has full access to the AWS account.
- **IAM User:** Represents an individual or application.
- **IAM Group:** Organises users and manages their permissions collectively.

**Important:** Follow the principle of least privilege by giving users only the permissions they need to perform their tasks.

## 2.2 IAM Permissions

**IAM Permissions** control what users and groups can do within AWS.

### 1. IAM Policies

IAM users and groups are assigned **policies**, which are JSON documents that define what actions are allowed or denied.

For example, a policy can allow a user to:
- View EC2 instances.
- Describe load balancers.
- View CloudWatch metrics.

### 2. Principle of Least Privilege

AWS follows the **Principle of Least Privilege**, meaning users should only receive the permissions they need to perform their tasks.

For example, if someone only needs to read database information, they should not have permission to delete or modify it.

### Key Takeaway

IAM Policies control what users can access and what actions they can perform.

**Remember:**
- **Policies:** JSON documents defining permissions.
- **Allow:** Grants permission to perform an action.
- **Deny:** Blocks an action.
- **Least Privilege:** Give users only the permissions they need.

**Important:** Always follow the Principle of Least Privilege to keep your AWS environment secure.

## 2.3 IAM Policies Inheritance

**Policy Inheritance** means users receive permissions through the IAM groups they belong to.

### 1. How Does Policy Inheritance Work?

- Users inherit permissions assigned to their groups.
- A user belonging to multiple groups inherits permissions from all those groups.
- This makes managing permissions easier without assigning everything individually.

**Example:**

- **Alice, Bob and Charles:** Belong to the Developers group and inherit its permissions.
- **Charles:** Also belongs to DevOps, so he inherits permissions from both groups.
- **David:** Belongs to Operations and DevOps, so he inherits permissions from both.
- **Fred:** Belongs to Operations but also has an individual inline policy.

### 2. Inline Policies

**Inline Policies** are policies attached directly to an individual IAM user, group or role rather than managed separately as reusable policies.

They provide specific permissions for that identity.

For example, Fred may receive additional permissions that other Operations team members don't have.

### Key Takeaway

**Remember:**
- **Group Policies:** Permissions shared by group members.
- **Multiple Groups:** Users inherit permissions from all their groups.
- **Inline Policies:** Policies directly attached to an individual identity.

**Important:** Manage permissions through groups where possible, and use inline policies when specific identities need unique permissions.

## 2.4 IAM Policy Structure

IAM policies are JSON documents that define permissions in AWS.

### 1. Policy Components

- **Version:** Policy language version, usually `2012-10-17`.
- **ID:** Optional identifier for the policy.
- **Statement:** Defines one or more permission rules.

### 2. Statement Components

- **Sid:** Optional label identifying the statement.
- **Effect:** Specifies `Allow` or `Deny`.
- **Principal:** Who the policy applies to (used in resource-based policies).
- **Action:** What actions are allowed or denied, e.g. `s3:GetObject`.
- **Resource:** Which AWS resource the actions apply to.
- **Condition:** Optional rules, such as allowing access only from a specific IP address.

### 3. Example

![alt text](image.png)

### Key Takeaway

An IAM policy defines **who can do what, to which resource, and under what conditions**.

**Remember:** Policies use JSON, and AWS provides prebuilt policies so you don't always need to create them from scratch.

## 2.5 AWS Password Policy

AWS allows you to configure password policies to keep accounts secure.

### Key Password Policy Settings

- **Minimum Password Length:** Require at least 12 characters. Longer passwords are generally more secure.
- **Character Requirements:** Require uppercase, lowercase, numbers, and special characters (e.g. `@`, `#`, `!`).
- **Password Changes:** Allow IAM users to change their own passwords.
- **Password Expiration:** Require users to change passwords after a set period.
- **Password Reuse Prevention:** Prevent users from reusing previous passwords.

### Production Environments

- Larger organizations typically use **SSO (Single Sign-On)** or other secure authentication methods instead of relying solely on passwords.
- For personal AWS accounts, use strong, unique passwords and enable **MFA (Multi-Factor Authentication)**.

**Key Takeaway:** Use strong passwords and MFA for personal accounts. In production environments, SSO is generally preferred for centralized and more secure authentication.

## 2.6 MFA (Multi-Factor Authentication)

MFA is one of the simplest and most effective ways to secure your AWS account.

### Why Is MFA Important?

- AWS accounts contain critical resources and sensitive information.
- If someone gains access, they could modify or delete resources, launch expensive services, or even run Bitcoin mining operations, resulting in unexpected bills.
- MFA protects your account even if someone steals your password.

### How MFA Works

MFA requires two factors to successfully log in:

1. **Something you know:** Your password.
2. **Something you have:** A security device, such as an authenticator app on your phone that generates a one-time code.

Think of MFA as having two locks on your door. Even if someone gets your password, they still need the second authentication factor to access your account.

### MFA in AWS

- You can enable MFA for individual IAM users.
- It is especially important to enable MFA on the **Root Account**, as it has full access to your AWS environment.
- Set up MFA as early as possible to protect your AWS account.

**Key Takeaway:** MFA adds an extra layer of security and significantly reduces the risk of unauthorised access to your AWS environment.

## 2.7 How Can Users Access AWS?

There are three main ways users can access AWS:

### 1. AWS Management Console
- Web-based interface used to manage AWS resources.
- Login using your password and ideally MFA.
- Useful for manual tasks such as creating EC2 instances, S3 buckets, and configuring resources.
- Also known as **ClickOps**.

### 2. AWS CLI (Command Line Interface)
- Allows users to manage AWS resources through the terminal.
- Uses **Access Keys** for programmatic authentication.
- Useful for scripting, automation, and managing resources quickly.

### 3. AWS SDK (Software Development Kit)
- Allows developers to interact with AWS services directly through code.
- Uses **Access Keys** for programmatic authentication.
- Commonly used by applications that need to interact with AWS automatically.

### Managing Access Keys

Access keys are used for programmatic access and consist of two parts:

- **Access Key ID:** Similar to a username.
- **Secret Access Key:** Similar to a password.

**Important Security Rules:**
- Never share your access keys or secret access keys.
- Never commit access keys to your code repositories.
- Keep your keys secure, as anyone with access to them could access your AWS resources.
- Only use access keys when necessary.

**Key Takeaway:** Use the AWS Management Console with a password and MFA for manual access. Use the CLI or SDK for programmatic access, and always protect your access keys.

## 2.8 What's the AWS CLI?

- **AWS CLI (Command Line Interface)** allows you to interact with AWS services directly from your terminal.
- Provides access to AWS service APIs through commands.
- Can manage resources such as S3 buckets and EC2 instances.
- Supports scripting and automation, reducing manual tasks (ClickOps).
- Example: `aws s3 cp` uploads files to an S3 bucket.
- Open-source and available on GitHub.

**Key Takeaway:** AWS CLI is a faster, more efficient way to manage and automate AWS resources without using the Management Console.

## 2.9 What's the AWS SDK?

- **AWS SDK (Software Development Kit)** allows applications to interact with AWS services programmatically using different programming languages.
- Provides prebuilt libraries for languages such as Python, JavaScript, Java, PHP, and C++.
- Allows developers to integrate AWS services directly into applications (e.g. uploading files to S3 or launching EC2 instances).
- Supports mobile development on Android and iOS.
- The AWS CLI is built on top of the AWS SDK for Python, known as **Boto3**.

**Key Takeaway:** The AWS SDK allows developers to integrate and manage AWS services directly through application code.

## 2.10 IAM Roles for Services

IAM Roles allow AWS services to securely access other AWS services using **temporary credentials**, without hardcoding access keys or passwords.

### Common Use Cases

- **EC2 Instance Roles:** Allow EC2 instances to access services like S3 and DynamoDB.
- **Lambda Function Roles:** Allow Lambda functions to interact with other AWS services, such as CloudWatch.
- **CloudFormation Roles:** Allow CloudFormation to create and manage resources across multiple AWS services.

### Key Benefits

- No need to hardcode credentials.
- Uses temporary security credentials.
- Permissions can be controlled for each service.
- Provides secure access between AWS services.

**Key Takeaway:** If an AWS service needs to access another AWS service, use IAM Roles to provide secure access without storing long-term credentials.

## 2.11 IAM Security Tools

AWS provides two useful IAM security tools to help manage users, credentials, and permissions.

### 1. IAM Credentials Report
- Account-level report showing all IAM users and their credential status.
- Shows which users have access keys and MFA enabled.
- Shows when passwords and access keys were last used or changed.
- Helps monitor overall account security.

### 2. IAM Access Advisor
- User-level tool showing which AWS services a user has permission to access.
- Shows when each service was last accessed.
- Helps identify and remove unnecessary permissions.

### Key Concept: Least Privilege

Give users only the permissions they need to perform their jobs.

**Key Takeaway:** The Credentials Report provides an overview of account security, while Access Advisor helps identify and remove unnecessary user permissions.

## 2.12 IAM Guidelines & Best Practices

Follow these best practices to keep your AWS environment secure:

- **Avoid Using the Root Account:** Only use it for initial setup and essential account-level tasks. Use IAM users or roles for everyday access.
- **One User = One AWS Account:** Each physical user should have their own login. Never share credentials.
- **Use IAM Groups:** Assign users to groups and manage permissions through groups.
- **Strong Password Policy:** Enforce minimum password lengths and strong password requirements.
- **Enable MFA:** Require Multi-Factor Authentication for all users, especially those accessing sensitive resources.
- **Use IAM Roles for AWS Services:** Use roles for EC2, Lambda, and other services instead of hardcoding credentials.
- **Secure Access Keys:** Protect access keys used with the CLI and SDK. Treat them like passwords.
- **Audit Permissions Regularly:** Use IAM Credentials Reports and Access Advisor to identify unnecessary permissions.
- **Never Share Credentials:** Keep IAM user credentials and access keys private.

**Key Takeaway:** Follow the principle of least privilege, enable MFA, use IAM roles, and regularly review permissions to maintain a secure AWS environment.

# 3. EC2 and Compute

## 3.1. Amazon EC2

**EC2 (Elastic Compute Cloud)** is an AWS Infrastructure as a Service (IaaS) offering that allows you to rent virtual machines (servers) in the cloud.

### What EC2 Provides

- **Virtual Machines:** Launch and configure servers with your preferred operating system and specifications.
- **EBS (Elastic Block Store):** Provides virtual storage drives for EC2 instances, similar to a hard drive.
- **ELB (Elastic Load Balancing):** Distributes incoming traffic across multiple EC2 instances to prevent individual servers from becoming overloaded.
- **ASG (Auto Scaling Groups):** Automatically adds or removes EC2 instances based on demand.

### Key Concepts

- **Scale Out:** Add more EC2 instances when demand increases.
- **Scale In:** Remove EC2 instances when demand decreases.
- **Pay-as-you-go:** Pay for the resources you use.

**Key Takeaway:** EC2 provides flexible, scalable virtual machines in AWS. Understanding virtual machines, storage, load balancing, and auto scaling is fundamental to cloud computing.

## 3.2. EC2 Sizing & Configuration Options

When launching an EC2 instance, you can configure several options depending on your application's requirements.

### Key Configuration Options

- **Operating System (OS):** Choose between Linux, Windows, macOS, and other supported operating systems.
- **Compute Power:** Select the number of CPUs and processing power (vCPUs) required.
- **Memory (RAM):** Choose how much RAM your instance needs to run applications efficiently.
- **Storage:**
  - **EBS (Elastic Block Store):** Persistent storage attached to your instance, like a hard drive.
  - **EFS (Elastic File System):** Shared storage accessible by multiple instances.
  - **Instance Store:** Hardware-level storage physically attached to the host. Fast but temporary; data can be lost when the instance is stopped or terminated.
- **Networking:** Configure network performance and public IP addresses to allow internet access.
- **Security Groups:** Act as virtual firewalls, controlling incoming and outgoing traffic.
- **Bootstrap Script (EC2 User Data):** Automatically runs scripts when an instance launches for the first time. Useful for installing software, updates, and configuring applications.

![alt text](image-1.png)

### Key Takeaway

Choose your EC2 configuration based on your application's requirements. Incorrect sizing can lead to poor performance or unnecessary costs.

## 3.3. EC2 User Data

**EC2 User Data** allows you to run scripts automatically when an EC2 instance launches for the first time. It's used to bootstrap and automate instance setup.

### Common Use Cases

- **System Updates:** Automatically install the latest updates and security patches.
- **Software Installation:** Install applications such as Nginx or Apache.
- **Download Files:** Download packages, configuration files, or application code.
- **Automation:** Run setup commands without manually logging into the instance.

### Important Things to Know

- User Data scripts run automatically on the first boot by default.
- Scripts run with **root privileges**, giving them full control over the system.
- Be careful when including commands or sensitive information in scripts.
- Useful for setting up multiple EC2 instances consistently.

### Why Is It Useful for DevOps?

Instead of manually configuring every EC2 instance, you can automate the setup process using User Data.

**Key Takeaway:** EC2 User Data automates instance configuration at launch, saving time and making deployments more consistent.

## 3.4. EC2 Instance Purchasing Options

AWS offers several EC2 purchasing options depending on your workload, budget, and flexibility requirements.

### 1. On-Demand Instances
- Pay for compute capacity without long-term commitments.
- Flexible pricing, typically billed per second.
- **Use case:** Testing applications or running temporary, unpredictable workloads.

### 2. Reserved Instances
- Commit to a **1-year or 3-year term** in exchange for discounts.
- **Standard:** Best for predictable, long-term workloads.
- **Convertible:** Allows changes to instance configurations while retaining discounted pricing.
- **Use case:** Long-running production applications.

### 3. Savings Plans
- Commit to a certain amount of compute usage over 1 or 3 years.
- Receive discounted pricing with more flexibility than Reserved Instances.
- **Use case:** Long-term workloads where you want flexibility across instance types.

### 4. Spot Instances
- Use unused EC2 capacity at significantly reduced prices.
- AWS can interrupt and reclaim instances when capacity is needed.
- **Use case:** Batch processing, data analysis, and interruptible workloads.

### 5. Dedicated Hosts
- Rent an entire physical server dedicated to your use.
- Provides visibility and control over the underlying hardware.
- **Use case:** Specific software licensing and compliance requirements.

### 6. Dedicated Instances
- Instances run on hardware dedicated to a single AWS customer.
- Other AWS customers cannot share the underlying hardware.
- Unlike Dedicated Hosts, you don't control the physical server.
- **Use case:** Hardware isolation for security or compliance.

### 7. Capacity Reservations
- Reserve EC2 capacity in a specific Availability Zone (AZ).
- Guarantees capacity availability when needed.
- **Use case:** Critical workloads that require guaranteed capacity during periods of high demand.

### Quick Comparison

| Option | Best For |
|---|---|
| On-Demand | Flexibility |
| Reserved | Predictable, long-term workloads |
| Savings Plans | Long-term savings with flexibility |
| Spot | Cheap, interruptible workloads |
| Dedicated Hosts | Hardware control and licensing |
| Dedicated Instances | Hardware isolation |
| Capacity Reservations | Guaranteed capacity |

**Key Takeaway:** Choose your purchasing option based on workload requirements. Use On-Demand for flexibility, Savings Plans or Reserved Instances for predictable workloads, and Spot Instances for workloads that can tolerate interruptions.

# 4. Security Groups and Cloud Networking Basics

## 4.1. Introduction to Security Groups

**Security Groups (SGs)** act as virtual firewalls for EC2 instances, controlling incoming and outgoing network traffic.

### Key Concepts

- **Inbound Rules:** Control what traffic is allowed into an instance.
- **Outbound Rules:** Control what traffic is allowed out of an instance.
- **Allow Rules Only:** Security Groups only support allow rules. Anything not explicitly allowed is blocked.
- **IP Addresses:** Rules can specify which IP addresses are allowed to communicate with an instance.
- **Other Security Groups:** Rules can reference other security groups to control communication between instances.
- **Stateful:** If inbound traffic is allowed, the response traffic is automatically allowed, and vice versa.

### Example: Hosting a Website

If you're hosting a website on an EC2 instance, you could configure:

- **Port 80:** Allow HTTP traffic.
- **Port 443:** Allow HTTPS traffic.
- **Port 22:** Allow SSH access only from trusted IP addresses.

Everything else is blocked unless explicitly allowed.

**Key Takeaway:** Security Groups act as virtual firewalls for EC2 instances, controlling which traffic is allowed in and out of your AWS resources.

## 4.2. Security Groups – Deeper Dive

Security Groups act as virtual firewalls for EC2 instances, controlling which ports, IP addresses, and traffic are allowed.

### What Do Security Groups Control?

- **Ports:** Control which ports are open on your instance (e.g. port 80 for HTTP).
- **Authorised IP Ranges:** Restrict access using IPv4 or IPv6 addresses.
- **Inbound Traffic:** Controls traffic entering your instance.
- **Outbound Traffic:** Controls traffic leaving your instance.

### Example Security Group Rules

![alt text](image-2.png)

### Important Concepts

- `0.0.0.0/0` means any IPv4 address (open to the world).
- `/32` represents a single IPv4 address.
- You can configure rules for both IPv4 and IPv6.
- Only open the ports your application actually needs.

### Security Best Practices

- Only allow necessary ports.
- Restrict SSH access (port 22) to trusted IP addresses.
- Avoid exposing databases and sensitive services publicly.
- Keep inbound and outbound rules as restrictive as possible.

**Key Takeaway:** Keep Security Group rules as tight as possible. Only allow the ports and IP addresses your application needs to minimise exposure to attacks.

![alt text](image-3.png)

## 4.3. Security Groups – Good to Know

### Key Concepts

- **Reusable:** The same Security Group can be attached to multiple EC2 instances.
- **Region & VPC Specific:** Security Groups belong to a specific AWS Region and VPC. They cannot be used across different Regions or VPCs.
- **Outside the EC2 Instance:** Security Groups act as a layer of protection before traffic reaches the instance.
- **Separate SSH Security Groups:** Best practice is to create a dedicated Security Group for SSH access (port 22).

### Default Security Group Behaviour

- **Inbound Traffic:** Blocked by default. You must explicitly allow traffic such as HTTP, HTTPS, and SSH.
- **Outbound Traffic:** Allowed by default. Instances can connect to the internet and other resources unless restricted by outbound rules.

### Troubleshooting Security Groups

| Problem | Likely Cause |
|---|---|
| Connection times out | Security Group may be blocking traffic. |
| Connection refused | Application or service may not be running, or there may be an instance configuration issue. |

### Security Best Practices

- Reuse Security Groups where appropriate.
- Keep SSH access separate and restricted to trusted IPs.
- Check Security Group rules first when troubleshooting connectivity.
- Only allow the inbound and outbound traffic your application requires.

**Key Takeaway:** Security Groups are reusable, Region and VPC specific, and block inbound traffic by default while allowing outbound traffic. Understanding these behaviours makes troubleshooting much easier.

## 4.4. Referencing Other Security Groups

### Key Concepts

- **Security Group References:** You can reference another Security Group in a rule instead of specifying individual IP addresses.
- **Inbound Rules:** A Security Group can allow traffic from instances associated with other Security Groups.
- **Dynamic IP Addresses:** Access remains valid even when instances change IP addresses, as long as they remain associated with the referenced Security Group.

### How It Works

- An EC2 instance uses SG1 to control its inbound traffic.
- SG1 can allow traffic from SG2 and SG3 on specified ports.
- Any instance associated with SG2 or SG3 can send traffic to the instance protected by SG1, subject to the configured rules.
- You do not need to manually update IP addresses when instances change.

![alt text](image-6.png)

### Example: Microservices Architecture

- An application-tier Security Group can be allowed to communicate with a database-tier Security Group.
- The database Security Group references the application Security Group in its inbound rules.
- This allows application instances to access the database without listing their individual IP addresses.

### Benefits and Use Cases

- Simplifies Security Group management.
- Avoids constantly updating IP addresses.
- Makes communication between application tiers easier to control.
- Particularly useful in dynamic environments, such as Auto Scaling groups and clusters, where instances may frequently change.

**Key Takeaway:** Referencing other Security Groups allows instances to communicate securely without relying on fixed IP addresses. It is especially useful in environments where instances are frequently added, removed, or replaced.

## 4.5. Classic Ports to Know

### Key Concepts

- **Ports:** Each port number is associated with a particular service or network protocol.
- **Security Groups:** When configuring Security Group rules in AWS, you often need to allow or restrict traffic on specific ports.

### Important Ports and Protocols

| Protocol | Port | Purpose |
|---|---:|---|
| **SSH** | 22 | Securely connect to and manage Linux EC2 instances. |
| **SFTP** | 22 | Securely transfer files using SSH encryption. |
| **FTP** | 21 | Transfer files, but it is not secure and is generally replaced by SFTP. |
| **HTTP** | 80 | Access websites using unencrypted web traffic. |
| **HTTPS** | 443 | Access websites using encrypted web traffic with TLS. |
| **DNS** | 53 | Translate domain names (e.g. google.com) into IP addresses. |
| **RDP** | 3389 | Remotely connect to and manage Windows EC2 instances. |
| **SMTP** | 25 | Send email between mail servers. |
| **MySQL** | 3306 | Connect to MySQL databases. |
| **PostgreSQL** | 5432 | Connect to PostgreSQL databases. |

### Security Best Practices

- **Restrict SSH (Port 22):** Only allow access from trusted IP addresses.
- **Use SFTP Instead of FTP:** SFTP uses SSH to encrypt file transfers.
- **Use HTTPS:** Prefer encrypted web traffic over HTTP.
- **Limit Database Access:** Only allow database ports from trusted application servers or Security Groups.
- Only open the ports your application actually requires.

**Key Takeaway:** Know the common ports and their associated services. When configuring AWS Security Groups, only allow the necessary ports and restrict access to trusted sources.

## 4.6. Private vs Public IP (IPv4) Example

### Key Concepts

- **Private IP Addresses:** Used within private networks (e.g. company or home networks). They are not directly routable over the public internet.
- **Public IP Addresses:** Used to communicate over the internet and must be globally unique.
- **Routers (Layer 3):** Direct traffic between different networks.
- **Internet Gateway:** Acts like a home router, allowing a private network to communicate with the public internet.

### Network Address Translation (NAT)

- **NAT:** Translates private IP addresses into public IP addresses and vice versa.
- When a device accesses a website, its traffic passes through the router or Internet Gateway.
- The gateway enables communication between private networks and public internet services.

### Private vs Public IPs

| Private IP | Public IP |
|---|---|
| Used within private networks. | Used across the public internet. |
| Not directly routable over the internet. | Globally unique. |
| Can be reused across different private networks. | Must be unique globally. |

**Key Takeaway:** Internet Gateways allow private networks to access the public internet by using NAT to translate between private and public IP addresses.

![alt text](image-7.png)

## 4.7. Elastic IPs

### Key Concepts

- **Dynamic Public IP:** An EC2 instance may receive a new public IP when stopped and started.
- **Elastic IP:** A static public IPv4 address that you reserve in your AWS account.
- **Remapping:** You can move an Elastic IP between EC2 instances, but it can be associated with only one instance at a time.

### Costs

- AWS charges for Elastic IP addresses, including those associated with running instances.
- Unused or unassociated Elastic IPs are also charged.
- Release Elastic IPs you no longer need to avoid unnecessary costs.

### Use Cases

- Hosting websites or web servers that require a fixed public IP.
- Allowing external services to connect to an instance using a consistent IP.
- Maintaining stable DNS records when instances are stopped, started, or replaced.

### Best Practices

- Use Elastic IPs only when a static public IP is required.
- Release Elastic IPs when they are no longer needed.
- Consider whether a load balancer or another AWS networking service is more suitable.

**Key Takeaway:** Elastic IPs provide a static public IPv4 address that remains under your control and can be reassigned between instances. They are useful when external services require a consistent IP address.

# 5. Storage

## 5.1. What Is an EBS Volume?

### Key Concepts

- **EBS (Elastic Block Store):** A virtual network drive that can be attached to an EC2 instance.
- **Virtual Storage:** Works like a physical hard drive but exists in the AWS cloud.
- **Data Persistence:** Data remains stored on an EBS volume even when an EC2 instance is stopped or terminated, unless the volume is deleted.
- **Availability Zone Specific:** Each EBS volume belongs to one Availability Zone (AZ).

### How EBS Volumes Work

- EBS volumes can be attached to and detached from EC2 instances.
- You can detach a volume and attach it to another instance in the same Availability Zone.
- You cannot directly move an EBS volume between Availability Zones.
- **Snapshots:** You can create a snapshot of a volume and use it to create a new volume in another Availability Zone.

### Common Use Cases

- **Databases:** Store persistent database files.
- **Logs:** Keep application and system logs.
- **Files:** Store data that must remain available independently of the EC2 instance.

### Key Benefits

- Provides persistent storage for EC2 instances.
- Data survives instance stops and, depending on the volume's deletion settings, termination.
- Volumes can be detached and reattached when needed.

**Key Takeaway:** EBS provides persistent block storage for EC2 instances. Unlike temporary instance storage, EBS data can remain intact even when an instance is stopped or terminated.

## 5.2. AMI Overview

### Key Concepts

- **AMI (Amazon Machine Image):** A pre-configured template or blueprint used to launch EC2 instances.
- **Contents:** Can include an operating system, installed software, configurations, and monitoring tools.
- **Consistency:** Allows you to launch multiple instances with the same configuration without repeating manual setup.

### Types of AMIs

- **Public AMIs:** Provided by AWS or other publishers and available for others to use (e.g. Amazon Linux).
- **Custom AMIs:** Created from your own configured EC2 instances, allowing you to replicate your setup.
- **AWS Marketplace AMIs:** Provided by third-party vendors, often with software pre-installed. Some are free, while others are paid.

### How AMIs Work

- Create and configure an EC2 instance with the software and settings you need.
- Create an AMI from that instance.
- Use the AMI to launch new instances with the same configuration.
- AMIs are Region-specific, but you can copy them to other AWS Regions.

### Benefits and Use Cases

- **Faster Deployment:** Launch instances without manually installing and configuring everything.
- **Scalability:** Quickly create multiple identical instances.
- **Consistency:** Ensure instances use the same configuration across environments.
- **Reduced Human Error:** Minimise differences caused by manual setup.

**Key Takeaway:** An AMI is a reusable blueprint for EC2 instances. It makes launching, replicating, and scaling consistently configured instances much easier.

## 5.3. Amazon EFS – Elastic File System

### Key Concepts

- **EFS (Elastic File System):** A fully managed, scalable network file system provided by AWS.
- **Shared Storage:** Multiple EC2 instances can mount and access the same file system simultaneously.
- **NFS:** EFS uses Network File System (NFS), allowing Linux instances to mount it like a normal network drive.
- **Multi-AZ:** Designed for high availability, with data stored redundantly across multiple Availability Zones.

### How EFS Works

- Mount the same EFS file system across multiple EC2 instances.
- Instances can access and share the same files simultaneously.
- Storage automatically scales as more data is added.
- No need to manually provision or resize storage volumes.

### Common Use Cases

- **Shared Applications:** Multiple instances running the same application need access to shared files.
- **Content Management Systems:** Different instances access the same content and files.
- **Distributed Workloads:** Multiple instances need shared access to data.

### Advantages and Disadvantages

- **Scalability:** Automatically grows as storage requirements increase.
- **High Availability:** Supports access across multiple Availability Zones.
- **Shared Access:** Multiple EC2 instances can use the same file system.
- **Cost:** Generally more expensive than standard EBS storage, so use it when shared storage is genuinely required.

**Key Takeaway:** EFS is a managed, scalable file system that allows multiple EC2 instances to share files simultaneously. It is particularly useful for multi-AZ applications but can be more expensive than EBS.

# 6. Load Balancing and Scalability

## 6.1. Scalability & High Availability

### Key Concepts

- **Scalability:** The ability of an application or system to handle increasing workloads by adapting to demand.
- **High Availability (HA):** Ensures a system remains operational even when individual components fail.
- **Key Difference:** Scalability focuses on handling increased demand, while high availability focuses on keeping systems running.

### Types of Scalability

- **Vertical Scaling (Scaling Up):**
  - Increase the power of an existing instance or server.
  - Add more CPU, RAM, or storage.
  - The same server becomes more powerful.

- **Horizontal Scaling (Scaling Out):**
  - Add more instances or servers to handle increased demand.
  - Distributes workloads across multiple resources.
  - Allows scaling out (adding instances) and scaling in (removing instances).

### Scalability vs High Availability

| Scalability | High Availability |
|---|---|
| Handles increasing workloads. | Keeps systems running during failures. |
| Adds more power or instances. | Provides redundancy and backup resources. |
| Focuses on performance and capacity. | Focuses on reliability and uptime. |

### Example: Call Centre

- **Vertical Scaling:** Give one employee a faster computer and better equipment so they can handle more calls.
- **Horizontal Scaling:** Hire more employees to handle additional calls.
- **High Availability:** Have backup employees available so the call centre continues operating if someone becomes unavailable.

**Key Takeaway:** Scalability allows systems to handle increased demand, while high availability ensures they remain operational during failures. Both are important for reliable cloud architectures.

## 6.2. Vertical Scalability

### Key Concepts

- **Vertical Scaling (Scaling Up):** Increasing the resources of an existing server rather than adding more servers.
- Upgrade an EC2 instance to a larger instance type to get more CPU, RAM, and processing power.
- **Example:** Upgrade from a `t2.micro` instance to a `t2.large` instance.

### Common Use Cases

- **Non-Distributed Applications:** Systems that run on a single server.
- **Databases:** Services such as Amazon RDS and ElastiCache can benefit from larger instance sizes.
- **Performance Improvements:** Useful when applications need more resources to handle larger workloads or complex queries.

### Limitations

- **Hardware Limits:** Scaling is restricted by the largest available instance size.
- **Single Server Dependency:** You are still relying on one machine.
- **Horizontal Scaling:** Once vertical scaling reaches its limits, adding more servers may be necessary.

### Example

- Think of promoting an employee from a junior to a senior role.
- They receive more resources and can handle more responsibilities.
- Eventually, one person can only handle so much, so you need more people to share the workload.

**Key Takeaway:** Vertical scaling improves performance by making an existing instance more powerful. It is often a good first step, but it has hardware limits. Applications that need to grow beyond a single machine may require horizontal scaling.

## 6.3. Horizontal Scalability

### Key Concepts

- **Horizontal Scaling (Scaling Out):** Increasing the number of instances or servers to handle more workload.
- Instead of upgrading one machine, you add more machines and distribute the workload across them.
- **Distributed Systems:** Multiple instances work together rather than relying on one powerful machine.
- **Elasticity:** Instances can be added when demand increases and removed when demand decreases.

### Benefits

- **Increased Capacity:** More instances allow the application to handle higher traffic and workloads.
- **Resilience:** If one instance fails, other instances can continue handling requests.
- **Flexibility:** Scale out during traffic spikes and scale in when demand reduces.
- **Automation:** AWS services such as EC2 and Auto Scaling Groups make it easier to launch and remove instances automatically.

### Example: Website Traffic

- A website experiences a sudden increase in visitors.
- Additional EC2 instances are launched to handle the increased traffic.
- Workloads are distributed across the instances.
- When traffic decreases, unnecessary instances can be removed.

### Example: Call Centre

- **Vertical Scaling:** Give one employee better equipment to handle more calls.
- **Horizontal Scaling:** Hire more employees so calls can be shared between them.
- Adding more employees increases the overall capacity and means the call centre does not rely on one person.

**Key Takeaway:** Horizontal scaling increases capacity by adding more instances and distributing workloads. It improves both scalability and resilience, making it ideal for applications with unpredictable or fluctuating demand.

## 6.4. High Availability (HA)

### Key Concepts

- **High Availability (HA):** Designing applications to remain operational even if part of the infrastructure fails.
- **Multiple Availability Zones (AZs):** AWS applications commonly run across at least two AZs to reduce the risk of downtime.
- **Availability Zones:** Physically separate locations within an AWS Region, designed to operate independently.
- **Fault Tolerance:** If one AZ fails, another can continue providing the service.

### Types of High Availability

- **Passive High Availability:**
  - A primary system handles the workload while a secondary system remains on standby.
  - If the primary system fails, the secondary takes over.
  - **Example:** Amazon RDS Multi-AZ maintains a standby database in another AZ and can automatically fail over.

- **Active High Availability:**
  - Multiple instances actively handle workloads across different AZs.
  - If an instance or AZ fails, traffic is routed to the remaining healthy instances.
  - Commonly used with horizontal scaling and load balancing.

### Why High Availability Matters

- Protects applications against infrastructure failures.
- Reduces downtime during outages.
- Keeps services available to users if an AZ becomes unavailable.
- Improves reliability by avoiding dependence on a single location.

### Example: Two Data Centres

- Imagine a company operating two buildings in different cities.
- If one building loses power or its network connection, the second building continues operating.
- The service remains available despite the failure of one location.

**Key Takeaway:** High Availability keeps applications running by using redundant systems across multiple Availability Zones. If one location fails, another can take over or continue handling traffic.

## 6.5. High Availability & Scalability for EC2

### Vertical Scaling (Scaling Up)

- Increase the size of an existing EC2 instance by adding more CPU, RAM, or storage.
- **Example:** Upgrade from a small instance to a much larger instance as workload increases.
- **Limitation:** There is a maximum instance size, so vertical scaling has hardware limits.

### Horizontal Scaling (Scaling Out)

- Add more EC2 instances to handle increased workloads instead of upgrading one instance.
- **Auto Scaling Groups (ASG):** Automatically add or remove EC2 instances based on demand.
- **Example:** When website traffic increases, an ASG launches additional instances and removes them when traffic decreases.

### Load Balancing

- Distributes incoming traffic across multiple healthy EC2 instances.
- Prevents individual instances from becoming overloaded.
- Works alongside horizontal scaling to improve performance and availability.

### High Availability Across Multiple AZs

- Run EC2 instances across multiple Availability Zones (AZs).
- If one AZ fails, instances in another AZ can continue running the application.
- **Auto Scaling Groups:** Can distribute instances across multiple AZs.
- **Load Balancers:** Can distribute traffic across instances in different AZs and redirect traffic away from unhealthy instances.

### Example: Highly Available and Scalable Application

1. Start with an EC2 instance to run your application.
2. Scale vertically if more CPU or RAM is required.
3. Add more instances using horizontal scaling as demand increases.
4. Use an Auto Scaling Group to adjust the number of instances automatically.
5. Distribute instances across multiple AZs for high availability.
6. Use a load balancer to distribute traffic across healthy instances.

**Key Takeaway:** Combining vertical scaling, horizontal scaling, Auto Scaling Groups, load balancing, and multiple Availability Zones creates an EC2 architecture that can handle increased demand while remaining highly available and resilient to failures.

## 6.6. What Is Load Balancing?

### Key Concepts

- **Load Balancing:** Distributes incoming traffic across multiple servers or EC2 instances instead of sending everything to one instance.
- **Load Balancer:** Acts as a traffic controller, forwarding requests to available instances.
- **Elastic Load Balancing (ELB):** AWS service that distributes incoming traffic across EC2 instances.
- **Downstream:** Load balancers receive requests from users and forward them to backend instances.

![alt text](image-8.png)

### How Load Balancing Works

- The load balancer sits between users and EC2 instances.
- Incoming requests are distributed across multiple instances.
- It continuously checks the health of registered instances.
- If an instance becomes unhealthy, traffic is redirected to healthy instances.
- This improves application availability and responsiveness.

### Reverse Proxies

- **Reverse Proxy:** Sits between users and backend servers, handling and forwarding incoming requests.
- A reverse proxy can provide additional functionality beyond basic load balancing.
- **Application Load Balancer (ALB):** Can route traffic based on request content, such as URL paths or hostnames.
- Useful for directing requests to different applications or microservices.

### Example

- An application runs across three EC2 instances.
- An Elastic Load Balancer distributes incoming user requests across all three.
- If one instance fails, the load balancer stops sending traffic to it.
- The remaining healthy instances continue handling requests.

### Benefits

- **Scalability:** Distributes workloads across multiple instances.
- **High Availability:** Redirects traffic away from unhealthy instances.
- **Performance:** Prevents individual instances from becoming overloaded.
- **Reliability:** Helps applications remain available when instances fail.

**Key Takeaway:** Load balancing distributes incoming traffic across multiple healthy instances, improving scalability, performance, and availability. AWS Elastic Load Balancing makes this process easier to manage.

## 6.7. Why Use a Load Balancer?

### Main Benefits

- **Spread the Load:** Distributes incoming traffic across multiple EC2 instances, preventing any one instance from becoming overloaded.
- **Single Point of Access:** Users connect to one load balancer DNS endpoint instead of needing individual instance IP addresses.
- **Handle Instance Failures:** Stops sending traffic to unhealthy instances and redirects requests to healthy ones.
- **Health Checks:** Regularly monitors instance health to determine where traffic should be sent.

### Advanced Features

- **SSL/TLS Termination:** Handles HTTPS encryption and decryption using SSL/TLS certificates, reducing the workload on backend instances.
- **Sticky Sessions:** Uses cookies to direct a user's requests to the same instance when session persistence is required.
- **High Availability Across AZs:** Distributes traffic across multiple Availability Zones, helping applications remain available if one AZ experiences problems.
- **Separate Public and Private Traffic:** Can route external user traffic and internal application traffic separately, improving security and traffic management.

### Why Load Balancers Are Important

- Improve application performance and responsiveness.
- Prevent individual instances from becoming overloaded.
- Provide automatic traffic redirection during instance failures.
- Support secure and highly available architectures.
- Provide a single DNS endpoint for users to access applications.

**Key Takeaway:** Load balancers do more than distribute traffic. They improve scalability, handle failures, perform health checks, support secure connections, and help maintain high availability across multiple Availability Zones.

## 6.8. Why Use an Elastic Load Balancer (ELB)?

### Key Concepts

- **ELB (Elastic Load Balancing):** AWS-managed load balancing service that distributes incoming traffic across multiple targets.
- **Fully Managed:** AWS handles the underlying infrastructure, maintenance, updates, and availability.
- **Less Configuration:** You configure traffic routing rules while AWS manages the load balancer infrastructure.

### Benefits of ELB

- **High Availability:** AWS manages the infrastructure to help keep the load balancer available.
- **Automatic Maintenance:** AWS handles upgrades, patches, and maintenance.
- **Reduced Management:** No need to manage, monitor, scale, or maintain your own load balancer infrastructure.
- **AWS Integration:** Works seamlessly with other AWS services.

### ELB Integrations

- **EC2:** Distributes traffic across EC2 instances.
- **Auto Scaling Groups:** Automatically sends traffic to newly added instances and stops routing to removed or unhealthy instances.
- **AWS Certificate Manager (ACM):** Manages SSL/TLS certificates used for HTTPS connections.
- **CloudWatch:** Monitors load balancer performance, traffic, and health.
- **Route 53:** Integrates with DNS routing.
- **AWS WAF:** Helps protect applications against common web attacks.
- **Global Accelerator:** Improves application availability and performance for users across different regions.

### Managed vs Self-Managed Load Balancers

| Self-Managed | Elastic Load Balancer |
|---|---|
| You manage maintenance and updates. | AWS handles maintenance and updates. |
| You manage scaling and monitoring. | AWS manages the underlying infrastructure. |
| Requires more administration. | Requires less operational effort. |
| May cost less upfront. | Has AWS service charges. |

**Key Takeaway:** ELB is a fully managed AWS load balancing service. Although it may cost more than running your own load balancer, it reduces operational work and integrates with services such as EC2, Auto Scaling, CloudWatch, and ACM.

## 6.9. Health Checks

### Key Concepts

- **Health Checks:** Allow a load balancer to determine whether EC2 instances are healthy and able to handle incoming requests.
- Without health checks, a load balancer might continue sending traffic to failed or unresponsive instances.

### How Health Checks Work

- The load balancer regularly sends requests to instances on a specified port and route.
- A common example is an HTTP request to a `/health` endpoint.
- **Healthy Response:** If the instance returns an expected status code, such as `200 OK`, it is considered healthy.
- **Unhealthy Response:** If the instance fails to respond or returns an unexpected status code, it is marked as unhealthy.
- The load balancer stops sending traffic to unhealthy instances.

### Why Health Checks Matter

- **Automatic Monitoring:** Continuously checks instance health without manual intervention.
- **Traffic Redirection:** Sends requests only to healthy instances.
- **Fault Tolerance:** Redirects traffic to remaining healthy instances when one fails.
- **User Experience:** Helps prevent users from accessing failed or unresponsive servers.

### Example

- An application runs across multiple EC2 instances behind a load balancer.
- One instance becomes unresponsive due to high CPU usage.
- The health check detects the problem and marks the instance as unhealthy.
- The load balancer stops routing traffic to that instance.
- Remaining healthy instances continue handling requests.
- Once the failed instance recovers and passes its health checks, it can receive traffic again.

**Key Takeaway:** Health checks allow load balancers to automatically detect unhealthy instances and redirect traffic to healthy ones, improving application availability and reliability.

## 6.10. Types of Load Balancers on AWS

### Types
- **CLB (Classic):** Older generation; supports basic HTTP, HTTPS, TCP, and SSL traffic.
- **ALB (Application):** Layer 7; supports HTTP, HTTPS, and WebSocket. Routes based on URLs, headers, and other request content. Ideal for web apps and microservices.
- **NLB (Network):** Layer 4; supports TCP, UDP, and TLS. Designed for high throughput and very low latency.
- **GWLB (Gateway):** Layer 3; used to deploy and scale network appliances such as firewalls and intrusion detection systems.

### Internal vs External
- **Internal:** Routes traffic within a VPC.
- **External:** Handles traffic from the public internet.

### Choosing a Load Balancer
- **ALB:** Modern web applications and content-based routing.
- **NLB:** High-volume traffic requiring low latency.
- **GWLB:** Firewalls and advanced network security.
- **CLB:** Legacy applications.

**Key Takeaway:** Choose ALB for web applications, NLB for high-performance network traffic, and GWLB for network appliances.

## 6.11. Load Balancer Security Groups

![alt text](image-9.png)

### Load Balancer Security Group
- Allows public traffic from `0.0.0.0/0`.
- Port **80:** HTTP traffic.
- Port **443:** HTTPS traffic.

### EC2 Security Group
- Allows traffic on port **80** (or the configured application port).
- Sets the **load balancer's security group as the source**.
- Prevents direct public access to EC2 instances.

### Traffic Flow
1. Users connect to the load balancer.
2. The load balancer forwards traffic to EC2 instances.
3. EC2 instances accept traffic only from the load balancer.

**Key Takeaway:** Expose the load balancer to users, but restrict EC2 access to traffic coming through the load balancer.

## 6.12. Application Load Balancer (ALB)

- Operates at **Layer 7 (Application Layer)**.
- Handles HTTP and HTTPS traffic.
- Routes requests based on URLs, headers, and cookies.
- Distributes traffic across multiple target groups and applications.
- Supports multiple applications on one EC2 instance, useful for containers.
- Supports **HTTP/2** and **WebSockets** for efficient communication and real-time updates.

**Key Takeaway:** ALB is ideal for modern web applications because it routes traffic based on request content and supports advanced web protocols.

### ALB Advanced Features

![alt text](image-10.png)

- **Multiple Target Groups:** Routes traffic to EC2 instances, Lambda functions, or containers.
- **Path-Based Routing:** Routes requests based on URL paths (e.g. `/users`, `/posts`).
- **Host-Based Routing:** Routes requests based on domain names.
- **Query String & Header Routing:** Routes based on query parameters or HTTP headers e.g Headers(coderco.io/id=456&order=false)
- **Container Support:** Works with Docker and Amazon ECS.
- **Dynamic Port Mapping:** Directs traffic to containers running on different ports.

### Benefits
- Ideal for microservices and container-based applications.
- One ALB can route traffic to multiple applications.
- Reduces the need for separate load balancers, lowering costs and simplifying management.

**Key Takeaway:** ALB supports flexible, content-based routing, allowing multiple services to share one load balancer.

### ALB HTTP Traffic Routing

- Users send HTTP/HTTPS requests to the ALB.
- The ALB examines each request and routes it to the correct **target group** based on configured rules (paths, hosts, etc.).
- Target groups can contain EC2 instances, ECS containers, or Lambda functions.
- **Health checks** identify unhealthy targets; the ALB stops sending traffic to them.
- Separate target groups allow services to operate and scale independently.

**Example:**
- `/users` → User service
- `/search` → Search service

**Key Takeaway:** ALB routes web requests to the appropriate healthy target group, making it ideal for microservices and multi-service applications.

### ALB Target Groups

- **Target groups** are collections of resources that receive traffic from an ALB.
- Supported targets:
  - **EC2 instances:** Often managed by Auto Scaling Groups.
  - **ECS tasks:** Containers running applications.
  - **Lambda functions:** Process HTTP requests as events.
  - **Private IP addresses:** Direct routing to private resources.
- **Multiple target groups:** One ALB can route traffic to different services.
- **Health checks:** Monitor target health and stop routing traffic to unhealthy targets.

**Key Takeaway:** Target groups define where ALB sends traffic and help services scale independently.

### ALB – Good to Know

#### 1. DNS Name
- Every ALB receives an AWS-managed DNS hostname, typically ending in `elb.amazonaws.com`.
- Clients use this hostname to access applications through the load balancer.
- To use a custom domain, create a DNS record in **Route 53** pointing to the ALB.

#### 2. Client IP Address
- The ALB terminates the client's connection and creates a separate connection to the backend server.
- As a result, the backend may see the ALB's private IP instead of the original client's IP.
- ALB uses HTTP headers to forward the original connection information.

#### 3. Forwarded Headers

| Header | Information |
|---|---|
| `X-Forwarded-For` | Original client IP address |
| `X-Forwarded-Port` | Original client port |
| `X-Forwarded-Proto` | Original protocol (HTTP/HTTPS) |

#### 4. Why These Headers Matter
- **Logging:** Identify the actual client IP.
- **Security:** Apply IP-based access controls and rate limiting.
- **Auditing:** Track where requests originate.
- **Application behavior:** Detect whether clients connected using HTTP or HTTPS.

**Key Takeaway:** ALB forwards original client details through HTTP headers. Configure backend applications to read these headers when the real client information is required.

## 6.13. Network Load Balancer (NLB)

### Key Features
- Operates at **Layer 4 (Transport Layer)**.
- Supports **TCP, UDP, and TLS** traffic.
- Designed for extremely high performance and low latency.
- Handles millions of requests per second.
- Ideal for real-time applications, financial services, gaming, and communication systems.

### Static IP Addresses
- Provides one static IP address per Availability Zone.
- Supports **Elastic IPs** for fixed, predictable IP addresses.
- Useful when clients or external systems require IP whitelisting.

### When to Use NLB
- Applications requiring very low latency.
- High-throughput workloads.
- TCP/UDP-based applications, such as DNS and online gaming.
- Services requiring fixed IP addresses.

**Key Takeaway:** NLB is designed for high-performance applications that need low latency, massive traffic capacity, and static IP addresses. It has additional costs and is not covered by the AWS Free Tier.

### NLB – TCP (Layer 4)

- Operates at the **Transport Layer (Layer 4)**.
- Forwards TCP and UDP traffic based on configured ports and protocols.
- Routes traffic to different target groups, such as EC2 instances.
- Does not inspect HTTP headers or perform Layer 7 content-based routing.
- Does not terminate SSL/TLS connections in the same way as an ALB.

### Example
- TCP traffic on one port → User application target group.
- HTTP traffic on another port → Search application target group.

![alt text](image-11.png)

### NLB vs ALB
- **NLB:** Focuses on speed, low latency, and raw network performance.
- **ALB:** Understands HTTP/HTTPS requests and supports content-based routing.

**Key Takeaway:** Use NLB when performance and low-latency TCP/UDP traffic matter most. Use ALB when you need HTTP/HTTPS inspection and advanced routing.

## 6.14. Sticky Sessions (Session Affinity)

### What Are Sticky Sessions?
- Ensure a client is consistently routed to the **same backend instance**.
- Use cookies to remember which instance the client is connected to.
- Cookie expiration settings control how long the session affinity lasts.

### When to Use Them
- Applications storing session data locally on individual instances.
- E-commerce carts or user sessions that aren't shared between servers.

### Disadvantages
- Can cause **uneven traffic distribution** if too many users stick to one instance.
- May overload individual instances.
- Reduces the load balancer's ability to distribute traffic evenly.

**Key Takeaway:** Use sticky sessions when users need to remain connected to the same instance, but avoid them when possible if even traffic distribution is more important. Shared session storage can reduce the need for stickiness.

## 6.15. SSL/TLS – Basics

### What Are SSL/TLS Certificates?
- Enable **encryption in transit** (data is encrypted while travelling between clients and servers).
- Protect data from being intercepted or read by unauthorised parties.
- SSL (Secure Sockets Layer) is outdated; **TLS (Transport Layer Security)** is its modern replacement.
- The term "SSL certificate" is still commonly used, but modern certificates use TLS.

### Certificate Authorities (CAs)
- Trusted organisations that verify website identities and issue certificates.
- Examples:
  - DigiCert
  - GoDaddy
  - GlobalSign
  - Let's Encrypt

### Certificate Expiration
- Certificates have an expiry date and must be renewed.
- Expired certificates cause browser security warnings and can damage user trust.
- AWS Certificate Manager (ACM) can help manage certificates and renew eligible certificates automatically.

**Key Takeaway:** TLS certificates encrypt communication and verify website identity. Keep certificates valid and renewed to maintain secure connections.

### Load Balancer – SSL/TLS Certificates

#### Certificate Management
- Load balancers use **X.509 certificates** (SSL/TLS certificates) to secure HTTPS connections.
- **AWS Certificate Manager (ACM)** can create, renew, and manage certificates.
- You can also upload your own certificates.

#### HTTPS Listeners
When configuring an HTTPS listener, you can:
- Set a **default certificate** used when no other certificate matches.
- Add multiple certificates for different domains.
- Use **SNI (Server Name Indication)** to select the correct certificate based on the requested hostname.
- Configure security policies to control supported SSL/TLS versions and ciphers.

#### Traffic Flow
1. Client connects to the load balancer using **HTTPS** (encrypted).
2. The load balancer terminates the TLS connection.
3. It forwards requests to EC2 instances using HTTP (unencrypted) within the VPC, if configured this way.

**Key Takeaway:** Load balancers handle HTTPS encryption using TLS certificates. For end-to-end encryption, configure HTTPS between the load balancer and backend instances as well.

### SSL – Server Name Indication (SNI)

#### What Is SNI?
- Allows multiple SSL/TLS certificates to be used on the same load balancer or server.
- Enables multiple websites with different domain names to share one IP address.

#### How It Works
1. Client connects to the server.
2. During the TLS handshake, the client sends the requested hostname.
3. The server selects the matching SSL/TLS certificate.
4. If no certificate matches, the default certificate is used.

#### AWS Support
- Supported by **ALB, NLB, and CloudFront**.
- Not supported by the older **Classic Load Balancer (CLB)**.

**Key Takeaway:** SNI allows one load balancer to host multiple domains with different certificates without requiring a separate IP address for each domain.

### SSL Certificates Across Load Balancer Types

| Load Balancer | SSL/TLS Certificate Support |
|---|---|
| **CLB** | Supports one certificate per load balancer. Multiple domains with different certificates require separate CLBs. |
| **ALB** | Supports multiple certificates using SNI. |
| **NLB** | Supports multiple certificates using SNI. |

### Key Differences
- **CLB:** Limited certificate flexibility; can become costly when hosting multiple domains.
- **ALB:** Supports multiple domains and certificates through SNI.
- **NLB:** Also supports multiple certificates through SNI, suitable for high-performance applications requiring TLS.

**Key Takeaway:** ALB and NLB offer more flexible SSL/TLS certificate management through SNI, while CLB is limited to one certificate per load balancer.

## 6.16. Connection Draining (Deregistration Delay)

### What Is Connection Draining?
- Allows existing requests to finish before an instance is removed from a load balancer.
- The load balancer stops sending new requests to the instance but allows active connections to complete.
- Prevents interruptions when instances become unhealthy or are removed during scaling.

### AWS Terminology
- **CLB:** Connection Draining.
- **ALB/NLB:** Deregistration Delay.

### Configuration
- Default: **300 seconds (5 minutes)**.
- Can be configured from **0 to 3,600 seconds**.
- Short requests may need a shorter delay.
- Set to `0` to disable the waiting period.

**Key Takeaway:** Connection draining provides smoother deployments and scaling by allowing existing requests to finish before removing an instance.

## 6.17. Auto Scaling Groups (ASG)

### What Is an ASG?
- Automatically adjusts the number of running EC2 instances based on demand.
- **Scale Out:** Adds instances when traffic increases.
- **Scale In:** Removes instances when demand decreases.

![alt text](image-12.png)

### Key Features
- Maintains a configured minimum and maximum number of instances.
- Automatically registers new instances with a load balancer.
- Replaces unhealthy or terminated instances.
- Helps maintain application availability while controlling costs.

### Cost
- ASGs are free; you only pay for the AWS resources they manage, such as EC2 instances.

**Key Takeaway:** ASGs automatically add, remove, and replace EC2 instances to match demand, maintain availability, and avoid unnecessary costs.

### Auto Scaling Groups with Load Balancers

#### How They Work Together
- **Users:** Send traffic to the application.
- **Load Balancer (ALB):** Distributes incoming traffic across EC2 instances.
- **Health Checks:** Detect unhealthy instances and stop sending traffic to them.
- **Auto Scaling Group (ASG):** Automatically adds instances during high demand and removes them when demand decreases.

#### Using Custom AMIs
- Create a custom **AMI** containing pre-installed software and configurations.
- When the ASG scales out, new EC2 instances launch using this AMI.
- New instances are ready with the required software and configuration.

#### Example
During a major sales event:
1. Traffic increases.
2. ASG launches additional EC2 instances.
3. Load balancer distributes traffic across healthy instances.
4. When traffic decreases, ASG removes unnecessary instances.

![alt text](image-13.png)

**Key Takeaway:** The load balancer distributes traffic, while the ASG adjusts the number of EC2 instances. Together, they provide scalability, availability, and cost efficiency.

### Auto Scaling Group Attributes

#### 1. Launch Template
Defines how new EC2 instances are created. Preferred over older Launch Configurations.

Key settings:
- **AMI:** Pre-configured operating system and software.
- **Instance Type:** CPU, memory, and compute capacity.
- **User Data:** Startup scripts to install packages or configure software.
- **EBS Volumes:** Storage attached to instances.
- **Security Groups:** Control inbound and outbound traffic.
- **SSH Key Pair:** Allows secure instance access.
- **IAM Role:** Grants instances permission to access AWS services without storing access keys.
- **Network/Subnet:** Defines where instances are launched.
- **Load Balancer:** Allows new instances to be registered automatically.

#### 2. ASG Settings
- **Minimum Capacity:** Minimum number of instances.
- **Maximum Capacity:** Maximum number of instances.
- **Desired Capacity:** Target number of instances to maintain.
- **Scaling Policies:** Define when and how the ASG scales in or out.

**Key Takeaway:** Launch templates ensure consistent EC2 configurations, while ASG settings control instance capacity and scaling behaviour.

### Auto Scaling – CloudWatch Alarms & Scaling Policies

#### CloudWatch Alarms
- Monitor metrics such as CPU utilisation and custom metrics.
- Trigger actions when metrics reach configured thresholds.

#### Scaling Policies
- **Scale Out:** Adds EC2 instances when demand increases (e.g. high CPU usage).
- **Scale In:** Removes EC2 instances when demand decreases (e.g. low CPU usage at night).

#### How They Work Together
1. CloudWatch monitors ASG metrics.
2. An alarm triggers when a threshold is reached.
3. The ASG scaling policy takes action.
4. Instances are added or removed automatically.

**Key Takeaway:** CloudWatch monitors performance, while ASG scaling policies automatically adjust EC2 capacity to match demand and control costs.

### Auto Scaling – Scaling Policies

Auto Scaling Groups (ASGs) use scaling policies to automatically adjust the number of EC2 instances based on demand.

#### 1. Target Tracking Scaling
- Easiest scaling policy to configure.
- Set a target metric that AWS should maintain.
- AWS automatically adds or removes instances to maintain the target.
- Example: Maintain average CPU utilization at **40%**.

#### 2. Simple / Step Scaling
- Uses **CloudWatch alarms** to trigger scaling actions.
- You define thresholds and how many instances to add or remove.
- Examples:
  - CPU above 70% → add 2 instances.
  - CPU below 30% → remove 1 instance.
- Provides more control over scaling behavior.

#### 3. Scheduled Scaling
- Adjusts capacity at predefined times.
- Useful when demand patterns are predictable.
- Examples:
  - Increase instances every Monday at 10 AM.
  - Reduce capacity during predictable quiet periods.
  - Scale up before a major sales event.

**Key Takeaway**
- **Target Tracking:** Maintain a chosen metric target.
- **Step Scaling:** React to CloudWatch alarms and thresholds.
- **Scheduled Scaling:** Scale based on predictable time patterns.

ASGs automate capacity adjustments, helping applications handle changing demand while avoiding unnecessary EC2 costs.

# 7. Containers on AWS


## 7.1. Container-Related Services on AWS

AWS provides several services for running, managing, and storing containers.

### 1. Amazon ECS (Elastic Container Service)
- AWS-managed container orchestration service.
- Runs and manages Docker containers.
- Lets you define how many containers to run, which images to use, and how they interact.
- AWS manages the orchestration platform.

![alt text](image-15.png)

### 2. Amazon EKS (Elastic Kubernetes Service)
- AWS-managed Kubernetes service.
- Uses open-source Kubernetes for container orchestration.
- AWS manages the Kubernetes control plane.
- Supports Kubernetes features such as scaling and load balancing.

### 3. AWS Fargate
- Serverless compute engine for containers.
- Works with both ECS and EKS.
- Removes the need to manage EC2 instances or underlying servers.
- You define your container workload; Fargate provisions and manages the infrastructure.

![alt text](image-16.png)

### 4. Amazon ECR (Elastic Container Registry)
- Managed repository for storing, managing, and retrieving container images.
- Similar to Docker Hub, but integrated with AWS.
- Supports private repositories and public image sharing.

### Quick Comparison

| Service | Main Purpose |
|---|---|
| **ECS** | AWS container orchestration |
| **EKS** | Managed Kubernetes |
| **Fargate** | Serverless container compute |
| **ECR** | Container image storage |

**Key Takeaway**
- **ECS:** Run and orchestrate containers using AWS.
- **EKS:** Run containers using Kubernetes.
- **Fargate:** Run containers without managing servers.
- **ECR:** Store and manage container images.

## 7.2. Amazon ECS – IAM Roles

With the **EC2 launch type**, ECS uses two main IAM roles:

### 1. EC2 Instance Profile
- Used by the EC2 instances running ECS containers.
- Provides permissions to the **ECS agent** running on each instance.
- Allows the agent to:
  - Communicate with ECS and report container status.
  - Send logs to CloudWatch.
  - Pull container images from ECR.
  - Access required AWS services.

### 2. ECS Task Role
- Defines the AWS permissions available to a running ECS task/container.
- Configured in the ECS task definition.
- Different tasks can have different permissions.

**Example:**
- Task A: Read files from S3.
- Task B: Read and write data in DynamoDB.

### Key Difference

| EC2 Instance Profile | ECS Task Role |
|---|---|
| Permissions for the EC2 instance and ECS agent | Permissions for the application running in the task |
| Supports ECS agent operations | Supports application access to AWS services |
| Used with EC2 launch type | Assigned to individual tasks |

![alt text](image-17.png)

**Key Takeaway**
The EC2 instance profile gives permissions to the ECS agent, while the ECS task role gives permissions to the application running inside a task. Follow the principle of **least privilege**: grant only the permissions each component needs.

## 7.3. Amazon ECS – Load Balancer Integrations

ECS supports different load balancers depending on application requirements.

### 1. Application Load Balancer (ALB)
- Operates at **Layer 7 (Application)**.
- Supports HTTP and HTTPS traffic.
- Best choice for most ECS web applications and microservices.
- Supports path-based routing to different ECS services or tasks.
- Example: `/api` routes to the API service, while `/frontend` routes to the frontend service.

![alt text](image-18.png)

### 2. Network Load Balancer (NLB)
- Operates at **Layer 4 (Transport)**.
- Supports TCP, UDP, and TLS traffic.
- Designed for high throughput and low latency.
- Suitable for gaming, real-time messaging, and AWS PrivateLink integrations.
- Does not support advanced Layer 7 routing, such as path-based routing.

### 3. Classic Load Balancer (CLB)
- Older generation load balancer.
- Has fewer features than ALB and NLB.
- Does not support Fargate.
- Mainly used for legacy applications.

### Quick Comparison

| Load Balancer | Layer | Best Use |
|---|---|---|
| **ALB** | Layer 7 | Web apps, HTTP/HTTPS, microservices |
| **NLB** | Layer 4 | High performance, TCP/UDP, low latency |
| **CLB** | Layer 4/7 | Legacy applications |

**Key Takeaway**
- **ALB:** Default choice for most ECS web applications.
- **NLB:** Choose for high-performance, low-latency workloads.
- **CLB:** Mainly for legacy compatibility.

## 7.4. Amazon ECS – Service Auto Scaling

ECS Service Auto Scaling automatically increases or decreases the desired number of ECS tasks based on demand.

### Scaling Metrics
ECS uses **AWS Application Auto Scaling** and can scale based on:
- **CPU Utilization:** Average CPU usage of the ECS service.
- **Memory Utilization:** Average memory usage (RAM).
- **ALB Request Count per Target:** Number of requests handled by each load balancer target.

### Scaling Policy Types

1. **Target Tracking**
   - Scales to maintain a target value for a specific CloudWatch metric.
   - Example: Maintain average CPU utilization at 50%.

2. **Step Scaling**
   - Scales based on specified CloudWatch alarms.
   - Example: Add tasks when CPU usage exceeds a threshold.

3. **Scheduled Scaling**
   - Scales at predefined dates and times.
   - Useful for predictable traffic patterns.

### ECS Scaling vs. EC2 Auto Scaling
- **ECS Service Auto Scaling:** Adjusts the number of ECS tasks (task level).
- **EC2 Auto Scaling:** Adjusts the number of EC2 instances (instance level).
- **Fargate Auto Scaling:** Easier to configure because Fargate is serverless and does not require managing EC2 instances.

**Key Takeaway**
ECS Service Auto Scaling adjusts the number of running tasks based on CPU, memory, or ALB request metrics. It supports target tracking, step scaling, and scheduled scaling. Remember: ECS scaling manages tasks, while EC2 Auto Scaling manages instances.

## 7.5. Amazon ECR (Elastic Container Registry)

### What Is Amazon ECR?
- AWS-managed service for storing, managing, and retrieving Docker images.
- Similar to Docker Hub, but integrated with AWS.
- Works seamlessly with ECS for deploying container images.

### Repositories
- **Private repositories:** Store internal or sensitive images with restricted access.
- **Public repositories:** Share images through the Amazon ECR Public Gallery.

### Key Features
- **ECS Integration:** ECS tasks can pull container images directly from ECR.
- **Storage:** Backed by Amazon S3 for durable image storage.
- **IAM Permissions:** Controls which users and services can access private images.
- **Vulnerability Scanning:** Scans images for security vulnerabilities.
- **Image Tagging:** Tags different image versions to manage updates.
- **Lifecycle Policies:** Automatically remove old or unused images to save storage space.

**Key Takeaway**
Amazon ECR is AWS's container image registry. It securely stores Docker images, integrates with ECS, controls access through IAM, and provides scanning and lifecycle management features.

## 7.6. Amazon EKS (Elastic Kubernetes Service)

### What Is Amazon EKS?
- Fully managed AWS service for running **Kubernetes** on AWS.
- Kubernetes is an open-source container orchestration platform.
- Automates container deployment, scaling, and management.
- AWS manages the Kubernetes control plane, including updates and patching.

### EKS vs. ECS

| ECS | EKS |
|---|---|
| AWS-native container orchestration | Managed Kubernetes service |
| Simpler API and AWS-focused | Uses open-source Kubernetes |
| Tightly integrated with AWS | More portable across cloud platforms |
| Best for AWS-native workloads | Best for existing Kubernetes workloads |

### EKS Launch Options

1. **EC2**
   - You manage the worker nodes (EC2 instances).
   - AWS manages the Kubernetes control plane.

2. **Fargate**
   - Serverless container execution.
   - No need to provision or manage EC2 instances.

### Use Cases
- Migrating existing on-premises Kubernetes workloads to AWS.
- Running Kubernetes applications across different cloud platforms.
- Deploying separate EKS clusters across multiple AWS regions.

### Monitoring
- **CloudWatch Container Insights** collects logs, metrics, and performance data from EKS clusters.
- Helps troubleshoot and optimize container workloads.

**Key Takeaway**
Amazon EKS lets you run Kubernetes on AWS without managing the control plane yourself. Choose EKS when you need Kubernetes compatibility, portability, or want to migrate existing Kubernetes workloads to AWS.

## 7.7. Amazon EKS – Architecture Diagram

### Amazon EKS – Architecture Diagram

![alt text](image-19.png)

### Main Components

1. **EKS Worker Nodes**
   - EC2 instances that run Kubernetes workloads.
   - Host Kubernetes pods and containers.
   - Can scale through an Auto Scaling Group (ASG).

2. **Pods**
   - Smallest deployable unit in Kubernetes.
   - Contain one or more containers.
   - Run application workloads on worker nodes.

3. **VPC**
   - Private network containing the EKS infrastructure.
   - Allows AWS components to communicate securely.

4. **Availability Zones (AZs)**
   - EKS infrastructure is distributed across multiple AZs.
   - Provides high availability and fault tolerance.
   - If one AZ fails, others can continue running.

5. **Private Subnets**
   - Host EKS worker nodes.
   - Keep infrastructure isolated from direct public internet access.

6. **Elastic Load Balancer (ELB)**
   - Distributes incoming application traffic across worker nodes.
   - Helps route traffic to healthy nodes.

7. **NAT Gateway**
   - Allows private-subnet nodes to access the internet outbound.
   - Used for pulling Docker images and downloading updates.
   - Avoids exposing worker nodes directly to the public internet.
   - Typically deployed in each AZ.

### How Everything Works Together
1. Users send requests to the application.
2. The load balancer distributes traffic across EKS worker nodes.
3. Worker nodes run pods containing application containers.
4. Auto Scaling Groups can add or remove worker nodes based on demand.
5. NAT Gateways allow private nodes to access external resources.
6. Multiple AZs provide availability if one zone experiences problems.

**Key Takeaway**
Amazon EKS uses worker nodes to run pods and containers inside a VPC. Load balancing distributes traffic, Auto Scaling adjusts capacity, NAT Gateways provide outbound internet access, and multiple AZs improve availability and fault tolerance.

## 7.8. Amazon EKS – Node Types

EKS provides three ways to run Kubernetes workloads:

### 1. Managed Node Groups
- AWS creates and manages the EC2 worker nodes.
- Nodes run in an EKS-managed Auto Scaling Group.
- Supports:
  - **On-Demand Instances:** Pay for usage.
  - **Spot Instances:** Cheaper, but can be interrupted by AWS.
- Best for convenience with less infrastructure management.

### 2. Self-Managed Nodes
- You create, configure, and manage the EC2 worker nodes yourself.
- Nodes are registered with the EKS cluster.
- Can use:
  - EKS-optimized AMIs.
  - Custom AMIs for greater customization.
- Supports On-Demand and Spot Instances.
- Offers more control but requires more maintenance.

### 3. AWS Fargate
- Serverless option for running EKS pods.
- No EC2 instances or worker nodes to manage.
- You define CPU and memory requirements.
- AWS manages the underlying infrastructure.
- Easiest to operate, but can be more expensive in some cases.

### Quick Comparison

| Node Type | Management | Main Benefit |
|---|---|---|
| Managed Node Groups | AWS manages EC2 nodes | Convenience |
| Self-Managed Nodes | You manage EC2 nodes | Customization and control |
| Fargate | AWS manages infrastructure | Serverless, no nodes to manage |

**Key Takeaway**
- **Managed:** Less operational work.
- **Self-managed:** More control and responsibility.
- **Fargate:** Serverless; no worker nodes to manage.

# 8. Serverless

## 8.1. Serverless Overview

### What Is Serverless?
- Serverless is a cloud computing model where you don't manage the underlying servers or infrastructure.
- You focus on writing and deploying application code.
- AWS handles server provisioning, maintenance, and infrastructure management.

### Function as a Service (FaaS)
- Serverless commonly uses **function-based deployments**.
- You deploy individual functions that run when triggered by events.
- With AWS, the main example is **AWS Lambda**.
- You pay based on execution rather than managing servers continuously.

### Serverless Beyond Functions
Serverless also includes managed AWS services where AWS handles the underlying infrastructure, such as:
- **Amazon DynamoDB:** Serverless database.
- **Amazon SQS:** Managed messaging queue.
- **Amazon S3:** Managed object storage.

### Important Clarification
- Serverless does **not** mean there are no servers.
- Servers still exist, but AWS manages them behind the scenes.
- You don't need to provision, maintain, or manage them.

**Key Takeaway**
Serverless lets you focus on application code and business logic instead of infrastructure. AWS manages the servers behind the scenes, allowing applications and services to run without direct server management.

## 8.2. Serverless Services on AWS

AWS offers several serverless services for computing, databases, storage, messaging, and workflows.

### Main AWS Serverless Services

| Service | Purpose |
|---|---|
| **AWS Lambda** | Runs code in response to events without managing servers. |
| **Amazon DynamoDB** | Fully managed, serverless NoSQL database with automatic scaling. |
| **Amazon Cognito** | Handles user authentication, sign-ups, and logins. |
| **Amazon API Gateway** | Creates and manages APIs that connect users to backend services such as Lambda. |
| **Amazon S3** | Serverless object storage for files and static content. |
| **Amazon SNS** | Sends notifications and distributes messages to subscribers. |
| **Amazon SQS** | Queues messages between different application components. |
| **Amazon Kinesis Data Firehose** | Collects and delivers streaming data for analysis and storage. |
| **Amazon Aurora Serverless** | Managed relational database that automatically adjusts capacity based on demand. |
| **AWS Step Functions** | Coordinates and monitors workflows involving multiple Lambda functions or AWS services. |
| **AWS Fargate** | Runs containers without managing underlying EC2 instances. |

### Example: Serverless Web Application Architecture

![alt text](image-20.png)

1. **Users** log in through Amazon Cognito.
2. **Static content** (HTML, CSS, images) is stored in an S3 bucket.
3. **API Gateway** receives requests from the application.
4. **Lambda** executes backend application logic.
5. **DynamoDB** stores and retrieves application data.

### Key Takeaway
AWS provides serverless services for almost every application requirement:
- **Compute:** Lambda
- **Database:** DynamoDB, Aurora Serverless
- **Storage:** S3
- **Authentication:** Cognito
- **APIs:** API Gateway
- **Messaging:** SNS and SQS
- **Workflows:** Step Functions
- **Containers:** Fargate

These services reduce infrastructure management and can scale automatically based on demand.

## 8.3. Why Use AWS Lambda?

AWS Lambda is a serverless compute service that runs code on demand without managing servers.

### EC2 vs. AWS Lambda

| EC2 | AWS Lambda |
|---|---|
| Virtual servers in the cloud | Serverless compute |
| You manage server configuration and resources | AWS manages infrastructure |
| Runs continuously until stopped | Runs only when triggered |
| Pay for running instance time | Pay based on execution and resources used |
| Scaling requires configuration (e.g. ASG) | Automatically scales |
| Suitable for long-running applications | Suitable for short-running, event-driven tasks |

### Key Benefits of Lambda
- **No Server Management:** AWS handles the underlying infrastructure.
- **Runs on Demand:** Functions execute when triggered by events.
- **Cost Efficiency:** Pay for execution and resources consumed.
- **Automatic Scaling:** Adjusts the number of function executions based on demand.
- **Event-Driven:** Ideal for tasks such as processing files uploaded to S3.

**Key Takeaway**
With EC2, you manage virtual machines and their scaling. With Lambda, AWS manages the infrastructure, allowing you to focus on code. Lambda is best for short-running, event-driven workloads.

## 8.4. Benefits of AWS Lambda

### 1. Pay-Per-Use Pricing
- Pay per request and compute time (duration of execution).
- No need to pay for servers running 24/7.
- Free Tier (as stated in the course):
  - 1 million free requests per month.
  - 400,000 GB-seconds of compute time per month.

### 2. AWS Service Integration
- Integrates with other AWS services.
- Examples:
  - S3 file upload → trigger Lambda.
  - DynamoDB table changes → trigger Lambda.

### 3. Multiple Programming Languages
Supports languages such as:
- Python
- Node.js
- Java
- Go

### 4. Monitoring with CloudWatch
- Monitors Lambda function executions.
- Tracks execution frequency and duration.
- Helps identify errors and troubleshoot issues.

### 5. Configurable Resources
- Memory can be configured up to 10 GB (as stated in the course).
- Increasing memory also increases available CPU power and network performance.

**Key Takeaway**
AWS Lambda is cost-efficient, automatically scalable, integrates with AWS services, supports multiple programming languages, and provides monitoring through CloudWatch—all without managing servers.

## 8.6 AWS Lambda – Language Support

### Supported Languages
- Node.js (JavaScript)
- Python
- Java
- C# (.NET Core) / PowerShell
- Ruby
- Custom Runtime API (community-supported languages such as Rust or Golang)

### Lambda Container Images
- Container images must implement the **Lambda Runtime API**.
- For running arbitrary Docker images, **ECS/Fargate** is preferred.

### Key Takeaway
AWS Lambda supports several built-in language runtimes and custom runtimes. Container images used with Lambda must follow the Lambda Runtime API; use ECS/Fargate for arbitrary Docker images.

## 8.5 Serverless Examples

### 1. Automated Thumbnail Creation
- **S3 upload:** A user uploads an image to an S3 bucket.
- **Event trigger:** The upload automatically triggers a Lambda function.
- **Thumbnail generation:** Lambda processes the original image and creates a smaller thumbnail.
- **S3 storage:** The thumbnail is saved in a separate S3 bucket or location.
- **DynamoDB:** Lambda stores image metadata, such as its name and size, in a DynamoDB table.

**Benefits:**
- Fully automated image processing.
- No infrastructure or scaling to manage.
- Lambda runs only when triggered.
- Pay for Lambda execution, S3 storage, and database usage.

### 2. Scheduled Tasks with EventBridge
- **Amazon EventBridge:** Schedules events using fixed intervals or cron expressions.
- **Trigger:** EventBridge invokes a Lambda function on the configured schedule (e.g., every hour).
- **Lambda execution:** Performs tasks such as:
  - Backups
  - Cleanup jobs
  - Interacting with other AWS services

**Benefits:**
- No need for a continuously running server.
- Pay only for Lambda execution.
- Flexible scheduling: minutes, hours, days, or specific times.
- Fully managed and event-driven.

### Key Takeaway
Serverless architectures automate tasks without managing servers. S3 events can trigger Lambda for image processing, while EventBridge can schedule Lambda functions for recurring tasks. You pay for execution rather than maintaining always-running infrastructure.

# 9. AWS Networking

## 9.1 Amazon Networking on AWS

### Core AWS Networking Services

AWS networking connects resources and applications across the cloud. Three key services are:

#### 1. Amazon VPC (Virtual Private Cloud)
- Provides a private, isolated network within AWS.
- Allows you to launch and organize AWS resources in your own network.
- Controls network access and traffic flow through networking configurations and security rules.

#### 2. Amazon Route 53
- AWS's managed DNS (Domain Name System) service.
- Translates domain names (e.g., `google.com`) into IP addresses.
- Routes users to appropriate resources.
- Supports global traffic routing for performance and availability.

#### 3. Amazon CloudFront
- AWS's Content Delivery Network (CDN).
- Delivers content such as images, videos, and website files.
- Uses geographically distributed locations to serve content closer to users.
- Improves loading times and user experience for global audiences.

### Important Course Notes
- VPCs are a foundational part of AWS networking.
- The upcoming section builds a VPC step by step and explains its components.
- Resources such as NAT Gateways and NAT Instances may incur additional charges.
- Delete resources when finished with practical exercises to avoid unnecessary costs.

### Key Takeaway
AWS networking relies on VPC for private networking, Route 53 for DNS and traffic routing, and CloudFront for fast global content delivery. These services work together to connect and deliver AWS applications efficiently.

## 9.2 Understanding CIDR – IPv4

### What Is CIDR?
CIDR (Classless Inter-Domain Routing) notation consists of two components:

#### 1. Base IP
- Represents an IP address contained within the IP range.
- Examples:
  - `10.0.0.0`
  - `192.168.0.0`

#### 2. Subnet Mask
- Defines how many bits can change within the IP address.
- Written as a prefix length, such as `/0`, `/24`, or `/32`.
- Can be represented in two forms:

| CIDR Notation | Subnet Mask |
|---|---|
| `/8` | `255.0.0.0` |
| `/16` | `255.255.0.0` |
| `/24` | `255.255.255.0` |
| `/32` | `255.255.255.255` |

### Key Takeaway
A CIDR block combines a base IP address with a subnet mask (prefix length). The prefix determines the size of the IP range and how many bits are available for addresses within that range.

![alt text](image-21.png)

## 9.3 Public vs Private IP Addresses (IPv4)

### Private IP Addresses
- The Internet Assigned Numbers Authority (IANA) reserves specific IPv4 address ranges for private networks.
- Common private IP ranges:

| CIDR Range | Common Usage |
|---|---|
| `10.0.0.0/8` | Larger private networks |
| `172.16.0.0/12` | Commonly used by AWS default VPCs |
| `192.168.0.0/16` | Commonly used in home networks |

- Private IP addresses are intended for internal networks.
- They cannot be accessed directly over the public internet.

### Public IP Addresses
- IP addresses outside the private ranges are generally considered public.
- Public IP addresses can be accessed from anywhere on the internet.
- Exception: `127.0.0.0/8` is reserved for loopback addresses, used by a device to refer to itself.

### Key Takeaway
Private IP addresses are used within internal networks and are not directly accessible from the public internet. Public IP addresses enable communication over the internet.

## 9.4 Default VPC Walkthrough

### What Is the Default VPC?
- Every new AWS account automatically includes a **Default VPC**.
- It allows you to start using AWS services without manually creating a network.
- If you launch an EC2 instance without specifying a VPC or subnet, it is placed in the Default VPC.

### Default VPC Features

- **Internet connectivity:** Comes configured with internet access by default.
- **Public IPv4 address:** EC2 instances automatically receive a public IPv4 address, allowing internet access.
- **Private IP address:** Instances also receive a private IP address for internal communication.
- **DNS names:** Each EC2 instance is assigned public and private IPv4 DNS names, making it easier to connect to the instance.

### Key Takeaway
The Default VPC provides a ready-to-use network with internet connectivity. EC2 instances launched inside it automatically receive public and private IP addresses and corresponding DNS names.

## 9.5 VPC – Subnets (IPv4)

### What Is a Subnet?
- A subnet is a smaller network within a VPC.
- VPCs can be divided into multiple subnets to organize and isolate resources.
- Subnets can be placed across different Availability Zones (AZs) to improve:
  - Redundancy
  - High availability
- Subnets can be **public or private**, depending on their internet connectivity.

### AWS-Reserved IP Addresses

AWS reserves **5 IP addresses in every subnet**. These addresses cannot be assigned to your resources.

The first four and the last IP address are reserved:

| IP Address | Purpose |
|---|---|
| First IP (`.0`) | Network address |
| Second IP (`.1`) | VPC router |
| Third IP (`.2`) | Amazon DNS |
| Fourth IP (`.3`) | Reserved for future AWS use |
| Last IP (`.255` in a `/24`) | Network broadcast address (reserved by AWS) |

### Calculating Usable IP Addresses

To calculate usable IPs:

**Usable IPs = Total IPs − 5 AWS-reserved IPs**

| Subnet CIDR | Total IPs | Usable IPs |
|---|---:|---:|
| `/28` | 16 | 11 |
| `/27` | 32 | 27 |
| `/26` | 64 | 59 |
| `/24` | 256 | 251 |

### Example: Choosing a Subnet Size
Suppose you need **29 IP addresses** for your instances:

- `/27` provides 32 total IPs, but only 27 are usable. Not enough.
- `/26` provides 64 total IPs, with 59 usable IPs. This is sufficient.

Therefore, choose a `/26` subnet.

### Key Takeaway
AWS reserves 5 IP addresses in every subnet, reducing the number available to your resources. Always account for these reserved addresses when choosing a subnet CIDR range.

## 9.6 Internet Gateway (IGW)

### What Is an Internet Gateway?
- An **Internet Gateway (IGW)** allows resources inside a VPC, such as EC2 instances and ECS resources, to communicate with the internet.
- Acts as the connection between your VPC and the outside world.
- Allows resources to send and receive internet traffic.

### Key Features
- **Horizontally scalable:** Handles increasing amounts of network traffic.
- **Highly available:** Designed to avoid a single point of failure.
- **Redundant:** Provides reliable internet connectivity.

### Creating and Attaching an IGW
- An Internet Gateway is **not created automatically** when you create a VPC.
- You must:
  1. Create an Internet Gateway.
  2. Attach it to your VPC.
- A VPC can have only **one Internet Gateway attached** at a time.
- An Internet Gateway can only be attached to one VPC at a time.

### Important: An IGW Alone Does Not Provide Internet Access

Attaching an Internet Gateway to a VPC does not automatically give its resources internet access.

You must also configure the subnet's **route table** to direct internet-bound traffic through the Internet Gateway.

For example:
- Add a route for `0.0.0.0/0`.
- Set the Internet Gateway as the route target.

### Key Takeaway
An Internet Gateway connects a VPC to the internet, but route tables must also be configured to direct traffic through it. Both are necessary for internet connectivity.

## 9.7 Bastion Hosts

### What Is a Bastion Host?
- A **Bastion Host** is an EC2 instance located in a **public subnet**.
- It acts as a secure bridge for accessing EC2 instances in a private subnet.
- Private instances do not have direct internet access, helping protect sensitive systems such as databases and backend applications.

### How Bastion Hosts Work

1. Launch a Bastion Host in a public subnet.
2. Connect to the Bastion Host using SSH.
3. From the Bastion Host, SSH into EC2 instances in the private subnet.
4. Manage or maintain private instances without exposing them directly to the internet.

![alt text](image-22.png)

### Security Group Configuration

**Bastion Host Security Group:**
- Allow inbound SSH traffic (port 22).
- Restrict access to trusted public IP ranges, such as your office network.

**Private EC2 Security Group:**
- Allow inbound SSH traffic from the Bastion Host.
- Use the Bastion Host's private IP or, preferably, its security group as the source.

### Why Use Bastion Hosts?
- Provides controlled access to private instances.
- Prevents private instances from being directly exposed to the internet.
- Adds an extra layer of security.
- Allows administrators to perform maintenance and updates securely.

### Key Takeaway
A Bastion Host provides a secure entry point into a private subnet. Administrators connect to the Bastion Host first, then use SSH to access private EC2 instances without exposing them directly to the internet.

## 9.8 NAT Gateway

### What Is a NAT Gateway?
- NAT stands for **Network Address Translation**.
- A NAT Gateway is an AWS-managed service that allows instances in a **private subnet to access the internet**.
- It allows outbound connections but prevents unsolicited inbound connections from the internet.
- Common uses include:
  - Downloading software updates.
  - Accessing external APIs.
  - Connecting to external services.

### Key Features

- **Fully managed:** AWS handles maintenance, patches, and updates.
- **High availability and scalability:** Provides high bandwidth and automatically scales with traffic.
- **Elastic IP:** Uses an Elastic IP address.
- **Availability Zone specific:** A NAT Gateway is deployed in a specific AZ.
- **No security groups:** Unlike NAT Instances, NAT Gateways do not require security groups.

### Important Networking Requirements
- A NAT Gateway must be created in a **public subnet**.
- It requires an Internet Gateway (IGW) to access the internet.
- Private subnet route tables must direct internet-bound traffic (`0.0.0.0/0`) to the NAT Gateway.
- Instances in the same subnet as the NAT Gateway cannot use it.
- For availability across multiple AZs, create a separate NAT Gateway in each AZ.

### Bandwidth
- Starts with **5 Gbps** of bandwidth by default.
- Automatically scales up to **100 Gbps** according to the course.

### Costs
- You pay for:
  - NAT Gateway usage per hour.
  - Data processed through the NAT Gateway.
- Higher traffic means higher costs, so monitor usage carefully.

### Typical Architecture

Private EC2 instances → NAT Gateway (public subnet) → Internet Gateway → Internet

### Key Takeaway
A NAT Gateway allows resources in private subnets to initiate outbound internet connections without being directly exposed to incoming internet traffic. It is fully managed by AWS but incurs hourly and data-processing charges.

## 9.9 NAT Gateway – High Availability

### The Problem: Single-AZ NAT Gateway
- A NAT Gateway is highly available **within its own Availability Zone (AZ)**.
- However, it does not provide automatic cross-AZ redundancy.
- If resources across multiple AZs share one NAT Gateway, an outage in that NAT Gateway's AZ causes:
  - Resources in other AZs to lose outbound internet access.
  - Healthy EC2 instances to become unable to reach external services.

### The Solution: Multiple NAT Gateways
- Create a separate NAT Gateway in at least two different AZs.
- Configure each private subnet to use the NAT Gateway in its own AZ.
- This provides redundancy across Availability Zones.

### Example
- **AZ A:** Private EC2 instances use NAT Gateway A.
- **AZ B:** Private EC2 instances use NAT Gateway B.
- If AZ A fails, resources in AZ B can continue accessing the internet through NAT Gateway B.

### Why Is This Important?
- Improves high availability.
- Reduces dependency on a single AZ.
- Supports fault-tolerant architectures.
- Helps with disaster recovery planning.

### Key Takeaway
For high availability, deploy a NAT Gateway in each AZ containing private resources. This avoids a single-AZ failure disrupting outbound internet connectivity across your VPC.

## 9.10 NAT Gateway vs NAT Instance

### NAT Instance
- An alternative to a NAT Gateway for giving instances in a **private subnet** outbound internet access.
- You run and manage it yourself on an EC2 instance.
- For NAT Gateway features and high availability, see **9.8** and **9.9**.

### NAT Gateway vs NAT Instance

| Feature | NAT Instance |
|---|---|
| **Availability** | No built-in high availability; requires a failover script to switch to another instance |
| **Bandwidth** | Depends on the EC2 instance type |
| **Maintenance** | You manage patches, software updates, and the EC2 instance |
| **Cost** | Based on EC2 instance type and size, plus network charges |
| **Security groups** | Can attach security groups like any other EC2 instance |
| **Bastion Host** | Can also act as a Bastion Host (see **9.7**); NAT Gateways only forward traffic |

### Choosing Between Them
- **NAT Gateway:** Best for high-bandwidth, highly available setups with minimal management.
- **NAT Instance:** Gives more control and flexibility, but requires more configuration and maintenance.

### Key Takeaway
Use a managed NAT Gateway when you want a hands-off solution. Choose a NAT Instance when you need more control and are prepared to handle maintenance and failover yourself.

## 9.11 Network Access Control List (NACL)

### What Is a NACL?
- A **Network Access Control List (NACL)** filters traffic at the **subnet level**, allowing or denying it based on rules you define.
- Each subnet can have only **one NACL**, which applies to everything in that subnet.
- Every new subnet is assigned a default NACL, but you can create custom NACLs.
- **Stateless:** Unlike security groups, NACLs do not automatically allow return traffic. Inbound and outbound rules must both be defined explicitly.

### How NACL Rules Work
- Rules are numbered from **1 to 32,766**. Lower numbers have higher priority.
- **First match wins:** The first matching rule is applied, and no further rules are evaluated.
- The final rule, marked **`*`**, denies any traffic that does not match previous rules.
- Custom NACLs deny all traffic by default until you add rules.

### Example
- Rule **100:** Allow `10.0.0.10/32`
- Rule **200:** Deny `10.0.0.10/32`

Rule 100 wins because it has the lower rule number.

### Best Practices
- Number rules in increments of **100** (e.g., 100, 200, 300) so you can add rules in between later without renumbering.
- Use NACLs to block specific IP addresses for all resources in a subnet.

### Key Takeaway
NACLs are stateless subnet-level firewalls that evaluate numbered rules from lowest to highest. They add another layer of defence before traffic reaches your instances.

## 9.12 Security Groups & NACLs

### Security Groups vs NACLs

| Security Groups | NACLs |
|---|---|
| Operate at the **instance level** | Operate at the **subnet level** |
| Control traffic to and from individual EC2 instances | Control traffic at the subnet boundary for all resources inside |
| **Stateful:** Return traffic is automatically allowed | **Stateless:** Inbound and outbound traffic must both be explicitly allowed |

### Incoming Request
1. **NACL inbound rules** check traffic entering the subnet. If not allowed, the traffic is blocked.
2. **Security group inbound rules** check traffic before it reaches the EC2 instance. If not allowed, the traffic is blocked.
3. The security group automatically allows the response because it is stateful.
4. **NACL outbound rules** must also allow the response to leave the subnet, otherwise it will not reach the requester.

### Outbound Request
1. **Security group outbound rules** check traffic leaving the instance.
2. **NACL outbound rules** check traffic before it leaves the subnet.
3. **NACL inbound rules** must allow the return traffic, otherwise it is blocked before reaching the security group.

### Using Both Together
- Provides **layered security** at both the subnet and instance levels.
- Useful in multi-tier architectures that need strict control at different layers.
- If an instance cannot access the internet, check both its security groups and the subnet's NACL.

### Key Takeaway
Security groups are stateful and protect instances, while NACLs are stateless and protect subnets. Both layers must allow traffic for communication to work correctly.

## 9.13 VPC Peering

### What Is VPC Peering?
- **VPC Peering** privately connects two VPCs using AWS's internal network.
- The VPCs can communicate as if they were part of the same network, without using the internet.

### Key Features
- **Private connection:** Communication stays within AWS's internal network.
- **No overlapping CIDRs:** AWS does not allow peering between VPCs with overlapping IP ranges.
- **Non-transitive:** Peering connections are not passed on to other VPCs.
- **Route tables:** After creating the peering connection, update the route tables in each VPC so traffic can flow between instances.

### Example: Non-Transitive Peering
- VPC A is peered with VPC B.
- VPC B is peered with VPC C.
- VPC A and VPC C **cannot** communicate unless you create a separate peering connection between them.

### Common Use Cases
- **Between departments:** A sales application in one VPC reads data from a marketing database in another VPC without exposing data to the internet.
- **Between AWS accounts:** Connect VPCs in different accounts within the same organization, such as separate development and production environments that need to share certain resources.

### Key Takeaway
VPC Peering connects VPCs privately over the AWS network. Because it is non-transitive, create a peering connection between every pair of VPCs that needs to communicate and update their route tables.

## 9.14 VPC Peering – Good to Know

### Cross-Account and Cross-Region Peering
- **Cross-account peering:** Connect VPCs belonging to different AWS accounts.
- **Cross-region peering:** Connect VPCs located in different AWS Regions.
- Allows teams or departments to keep their infrastructure separate while communicating securely.

### Referencing Security Groups Across Accounts
- You can reference a security group in a peered VPC, even if it belongs to another AWS account, **as long as both VPCs are in the same Region**.
- The rule includes the AWS account ID associated with that security group.
- Avoids hardcoding IP addresses into traffic rules.

### Example: Development and Production
- Development and production are kept in separate AWS accounts for security.
- The development team sometimes needs access to certain resources in production.
- VPC Peering connects the VPCs, and security group references allow only the necessary traffic while keeping everything else isolated.

### Key Takeaway
VPC Peering works across AWS accounts and Regions. Combining it with same-Region security group references gives organizations with multiple accounts flexible control over traffic between environments.

## 9.15 VPC Endpoints (AWS PrivateLink)

### What Is a VPC Endpoint?
- **VPC Endpoints** are powered by **AWS PrivateLink**.
- They allow resources in your VPC to connect to AWS services, such as S3 and SNS, through a private network instead of the services' public URLs.

### Key Features
- **Security:** Keeps traffic within the AWS network.
- **No gateways required:** Private instances can reach AWS services without an Internet Gateway or NAT Gateway.
- **Reliability:** VPC Endpoints are redundant and scale horizontally to handle increasing load.

### Accessing AWS Services from a Private Instance

Without a VPC Endpoint:

Private EC2 instance → NAT Gateway → Internet → AWS service

With a VPC Endpoint:

Private EC2 instance → VPC Endpoint → AWS service

### Troubleshooting
- **DNS:** Check that DNS resolution is enabled for the VPC.
- **Route tables:** Check that traffic is routed to the VPC Endpoint.

### Common Use Cases
- Working with sensitive data.
- Environments where security and compliance are top priorities.

### Key Takeaway
VPC Endpoints give private instances direct, secure access to AWS services without sending traffic over the public internet.

## 9.16 Types of VPC Endpoints

### Interface Endpoints
- Powered by **AWS PrivateLink**.
- Create an **ENI (Elastic Network Interface)** with a private IP address, which instances use as the entry point to supported AWS services.
- Support most AWS services, such as **SNS** and **SQS**.
- Charged **per hour** and **per GB** of data processed, so monitor costs as data grows.
- Require a security group attached to the ENI to control traffic.

### Gateway Endpoints
- Do not create an ENI.
- Create a gateway that you add as a target in **route tables**.
- Only support **Amazon S3** and **Amazon DynamoDB**.
- Do not require security groups.
- **Free:** No hourly or per-GB charges.

### Interface vs Gateway Endpoints

| Interface Endpoints | Gateway Endpoints |
|---|---|
| Support most AWS services | Only support S3 and DynamoDB |
| Use an ENI with a private IP | Use route table entries |
| Require security groups | No security groups required |
| Hourly and data processing charges | Free |

### Key Takeaway
Use Gateway Endpoints for free, simple access to S3 and DynamoDB. Use Interface Endpoints when you need private access to other AWS services.

## 9.17 What Is IPv6?

### What Is IPv6?
- **IPv6** is the successor to **IPv4**.
- It solves the problem of running out of IPv4 addresses.

### IPv4 vs IPv6

| IPv4 | IPv6 |
|---|---|
| Around 4.3 billion addresses | Around 3.4 × 10³⁸ addresses |
| AWS has private and public IP addresses | Every IPv6 address in AWS is public |

### Key Features
- AWS does not have private IPv6 ranges like it does for IPv4.
- Resources using IPv6 can be reached directly over the internet unless secured appropriately.
- Provides enough addresses for the growing number of connected devices and large-scale deployments.

### IPv6 Address Format
- Uses **hexadecimal** digits: 0–9 and A–F.
- Segments are separated by **colons (`:`)** instead of dots.
- Much longer than an IPv4 address.
- **Shortening:** Consecutive zero segments can be replaced with a double colon (**`::`**), whether the zeros are at the beginning, middle, or end of the address.

### Key Takeaway
IPv6 provides a huge number of IP addresses for future growth. Because IPv6 addresses in AWS are public, resources using them need appropriate security controls.

## 9.18 IPv6 in VPC

### Dual Stack Mode
- **IPv4 cannot be disabled** for a VPC or its subnets, even when IPv6 is enabled.
- **Dual stack mode** allows resources to use both IPv4 and IPv6 at the same time.
- The Internet Gateway supports both protocols, allowing instances to reach the internet using either one.

### EC2 Instances in Dual Stack Mode
- **Private IPv4 address:** Used for internal communication within the VPC.
- **Public IPv6 address:** Reachable over the internet.

### Benefits
- Allows a gradual migration to IPv6 while maintaining IPv4 compatibility.
- Allows communication with clients and services using either IPv4 or IPv6.

### Key Takeaway
Enabling IPv6 in a VPC creates a dual stack environment. IPv4 remains active, making it easier to migrate to IPv6 without breaking existing setups.

## 9.19 IPv6 Troubleshooting

### The Problem: EC2 Instance Fails to Launch
- Every instance still needs an IPv4 address, even when using IPv6.
- If an EC2 instance fails to launch in a dual stack subnet, the subnet may have **run out of IPv4 addresses**.
- IPv4 address space is limited (see **9.5**), whereas IPv6 provides a vast address space and is unlikely to run out.

### The Solution: Add More IPv4 Address Space
- Provide additional IPv4 address space with a new IPv4 CIDR range.
- This allows you to launch more instances.

### Key Takeaway
If instances cannot launch in a subnet, check whether IPv4 addresses have run out. IPv6 does not remove the need for IPv4 addresses.

## 9.20 Egress-Only Internet Gateway

### What Is an Egress-Only Internet Gateway?
- An **Egress-Only Internet Gateway** is similar to a NAT Gateway (see **9.8**), but it is used exclusively for **IPv6 traffic**.
- Allows instances in private subnets to initiate outbound IPv6 connections to the internet.
- Blocks connections initiated from the internet towards those instances.

### Routing Requirements
- Update the private subnet's **route table** to direct outbound IPv6 traffic through the Egress-Only Internet Gateway.
- Without this route, instances cannot reach the internet over IPv6 through this gateway.

### Key Takeaway
Use an Egress-Only Internet Gateway when private instances need outbound IPv6 internet access but should not accept connections initiated from the internet.

## 9.21 IPv6 Routing

### Dual Stack Subnets
- In a dual stack VPC, the VPC and each subnet have both an **IPv4 CIDR block** and an **IPv6 CIDR block**.

#### 1. Public Subnet
- EC2 instances can have a private IPv4 address, a public Elastic IP, and a public IPv6 address.
- Both IPv4 and IPv6 traffic can reach the internet directly through the **Internet Gateway**.

#### 2. Private Subnet
- **IPv4:** Outbound traffic goes through a NAT Gateway in the public subnet (see **9.8**).
- **IPv6:** Outbound traffic can go directly through the **Internet Gateway**, without NAT.

### Route Tables

| Subnet | Internal VPC Traffic | Internet IPv4 Traffic | Internet IPv6 Traffic |
|---|---|---|---|
| **Public** | Local | Internet Gateway | Internet Gateway |
| **Private** | Local | NAT Gateway | Internet Gateway |

### Key Takeaway
IPv6 routing is similar to IPv4 routing, but IPv6 does not need NAT. Instances in both public and private subnets can send IPv6 traffic directly through an Internet Gateway.

## 9.22 IPv6 Routing Architecture

### Dual Stack Architecture
- A dual stack architecture routes **IPv4 and IPv6 traffic separately**, depending on which protocol the destination supports.

#### 1. Public Subnet
- Instances use an Elastic IP for IPv4 internet access and a public IPv6 address for IPv6 internet access.
- Both protocols reach the internet directly through the **Internet Gateway**.

#### 2. Private Subnet
- **NAT Gateway (IPv4):** Translates the instance's private IPv4 address into the NAT Gateway's Elastic IP.
- **Egress-Only Internet Gateway (IPv6):** Allows outbound internet access without making the instance directly accessible from the internet (see **9.20**).

### Route Tables

| Subnet | Internet IPv4 Traffic | Internet IPv6 Traffic |
|---|---|---|
| **Public** | Internet Gateway | Internet Gateway |
| **Private** | NAT Gateway | Egress-Only Internet Gateway |

### Key Takeaway
Public instances access the internet directly through an Internet Gateway using either protocol. Private instances use a NAT Gateway for outbound IPv4 and an Egress-Only Internet Gateway for outbound IPv6.

## 9.23 VPC Section Summary

### Core VPC Components
- **CIDR:** Defines the IPv4 and IPv6 IP address ranges of a VPC (see **9.2**).
- **Subnets:** Each subnet is tied to an Availability Zone and has its own CIDR (see **9.5**).
- **Internet Gateway:** Created at the VPC level and provides routing to and from the internet for IPv4 and IPv6 (see **9.6**).
- **Route tables:** Direct traffic from a subnet to destinations such as Internet Gateways, VPC Peering connections, and VPC Endpoints.

### Additional Access and Security Details
- **NAT Instance:** The older, traditional way of giving EC2 instances internet access. Requires additional configuration, such as disabling **source/destination checks**.
- **NACLs:** Remember to allow **ephemeral ports** required by certain connections in NACL rules.
- For Bastion Hosts, see **9.7**. For NAT Gateways, see **9.8**. For security groups and NACLs, see **9.11** and **9.12**.

### VPC Endpoint Services (PrivateLink)
- Connect a service provider's VPC privately to a customer's VPC.
- Do not require VPC Peering, a gateway, or a public network connection.
- Used with a **Network Load Balancer** or **ENI**.

### Transit Gateway
- Acts as a **hub** connecting multiple networks.
- Unlike VPC Peering, provides **transitive connectivity** between VPCs, VPNs, and Direct Connect connections.
- Networks can communicate without direct peering between every pair.

### Key Takeaway
A secure and scalable VPC combines well-planned CIDR ranges, subnets, and route tables with the right gateways, firewalls, and private connectivity options for your workloads.
