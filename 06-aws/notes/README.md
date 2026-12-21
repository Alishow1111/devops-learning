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