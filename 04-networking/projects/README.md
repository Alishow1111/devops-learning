# Hosting a Website on AWS EC2 with Nginx and Cloudflare

## Overview

This guide explains how to host a website using an AWS EC2 Ubuntu instance, Nginx and Cloudflare.

**Domain:** `alidevops.co.uk`  
**Web server:** Nginx  
**Cloud provider:** AWS EC2  
**Operating system:** Ubuntu  
**DNS and proxy:** Cloudflare

The setup covers EC2 configuration, Nginx installation, DNS, security groups, SSL certificates and troubleshooting Cloudflare Error 521.

---

## 1. Create and Connect to EC2

An Ubuntu EC2 instance was created through the AWS Management Console.

<img width="1562" height="211" alt="image" src="https://github.com/user-attachments/assets/77a55835-247a-4b44-bac2-47144e011b85" />


Connect using SSH:

```bash
ssh -i /path/to/your-key.pem ubuntu@YOUR_EC2_PUBLIC_IP
```

Keep the following information available:
- EC2 public IPv4 address.
- SSH private key.
- Attached security group.

For a permanent public IP, consider assigning an AWS Elastic IP.

---

## 2. Configure the EC2 Security Group

The security group allowed the following inbound rules:

| Type | Port | Source |
|---|---:|---|
| SSH | 22 | Your IP address |
| HTTP | 80 | 0.0.0.0/0 |
| HTTPS | 443 | 0.0.0.0/0 |

If traffic should only come through Cloudflare, HTTP and HTTPS can be restricted to Cloudflare's published IP ranges.

Avoid leaving all ports open to the internet.

---

## 3. Install and Start Nginx

Update Ubuntu and install Nginx:

```bash
sudo apt update
sudo apt install nginx -y
```

Start and enable Nginx:

```bash
sudo systemctl start nginx
sudo systemctl enable nginx
```

Check its status:

```bash
sudo systemctl status nginx
```

Test local HTTP:

```bash
curl -I http://localhost
```

The server returned:

```text
HTTP/1.1 200 OK
Server: nginx/1.28.3 (Ubuntu)
```

This confirmed that Nginx was running successfully.

---

## 4. Configure Cloudflare DNS

Navigate to:

**Cloudflare → alidevops.co.uk → DNS → Records**

Create or update these records:

| Type | Name | Content |
|---|---|---|
| A | @ | YOUR_EC2_PUBLIC_IP |

Replace the IP address with your EC2 public IPv4 address.

---

## 5. Troubleshoot Cloudflare Error 521

After configuring DNS, accessing the website returned:

**Cloudflare Error 521 – Web server is down.**

This indicated that Cloudflare could not establish a connection to the origin server.

Possible causes included:
- Nginx not running.
- Incorrect listening ports.
- Firewall or security group restrictions.
- Incorrect Cloudflare SSL configuration.

### Troubleshooting steps

**Check listening ports:**

```bash
sudo ss -tulpn
```

The output showed:
- Port 80: Nginx.
- Port 22: SSH.
- Port 443: No service listening.

**Check Nginx locally:**

```bash
curl -I http://localhost
```

Nginx returned `200 OK`, confirming local HTTP was working.

### Temporary solution: Cloudflare Flexible

Cloudflare was initially configured to use **Full** SSL mode, but Nginx was not listening on port 443.

Changing Cloudflare to **Flexible** allowed the website to load.

This confirmed that the origin HTTPS configuration needed attention.

Flexible mode was only a temporary workaround because it does not encrypt traffic between Cloudflare and the origin server.

---

## 6. Configure a Cloudflare Origin Certificate

To establish end-to-end encryption, a Cloudflare Origin Certificate was created.

Navigate to:

**Cloudflare → SSL/TLS → Origin Server → Create Certificate**

Include these hostnames:

```text
alidevops.co.uk
www.alidevops.co.uk
```

The certificate and private key were placed on EC2:

```text
/etc/nginx/ssl/cloudflare-origin.pem
/etc/nginx/ssl/cloudflare-origin.key
```

Create the SSL directory:

```bash
sudo mkdir -p /etc/nginx/ssl
```

Restrict access to the private key:

```bash
sudo chmod 600 /etc/nginx/ssl/cloudflare-origin.key
```

The private key should never be committed to GitHub or shared publicly.

---

## 7. Configure Nginx for HTTPS

Edit the default Nginx configuration:

```bash
sudo nano /etc/nginx/sites-enabled/default
```

Add the following HTTPS server block:

```nginx
server {
    listen 443 ssl;
    listen [::]:443 ssl;

    server_name alidevops.co.uk www.alidevops.co.uk;

    ssl_certificate /etc/nginx/ssl/cloudflare-origin.pem;
    ssl_certificate_key /etc/nginx/ssl/cloudflare-origin.key;

    root /var/www/html;
    index index.html index.htm index.nginx-debian.html;

    location / {
        try_files $uri $uri/ =404;
    }
}
```

Test and reload Nginx:

```bash
sudo nginx -t
sudo systemctl reload nginx
```

Check the service:

```bash
sudo systemctl status nginx
```

---

## 8. Test the Local HTTPS Connection

The initial test used `localhost`, resulting in a certificate hostname mismatch.

The certificate was issued for the domain, not `localhost`.

Use the actual domain in the test:

```bash
curl -kIv --resolve alidevops.co.uk:443:127.0.0.1 https://alidevops.co.uk/
```

The TLS 1.3 handshake completed successfully, confirming that:
- Nginx was listening on port 443.
- HTTPS was working locally.
- The Cloudflare Origin Certificate was being presented.

However, Nginx returned:

```text
HTTP/1.1 403 Forbidden
Server: nginx/1.28.3 (Ubuntu)
```

This means the HTTPS connection was established, but Nginx refused access to the requested resource.

---

## 9. Investigate the 403 Forbidden Error

The HTTPS configuration initially returned 403 Forbidden because the Nginx index directive did not include the default Ubuntu index file, index.nginx-debian.html.

The original configuration was:

```text
index index.html index.htm;
```

It was updated to:

```text
index index.html index.htm index.nginx-debian.html;
```

After updating the configuration, test and reload Nginx:

```bash
sudo nginx -t
sudo systemctl reload nginx
```

This resolved the 403 Forbidden issue, allowing Nginx to serve the default website page successfully over HTTPS.


## 10. Final Cloudflare SSL Configuration

Once the origin HTTPS connection works correctly, change Cloudflare SSL/TLS mode to:

**Full (strict)**

This provides encryption between:
- The visitor and Cloudflare.
- Cloudflare and the EC2 origin server.

Before enabling it, verify:
- The Origin Certificate is installed correctly.
- Both domain names are covered by the certificate.
- Nginx listens on port 443.
- The EC2 security group allows HTTPS.
- The website responds correctly over HTTPS.

Test both domains:

```bash
curl -I https://alidevops.co.uk
curl -I https://www.alidevops.co.uk
```

<img width="1286" height="415" alt="image" src="https://github.com/user-attachments/assets/1918fec5-f0f3-4351-b6ff-435ec4654af4" />


---

## 11. Useful Troubleshooting Commands

| Purpose | Command |
|---|---|
| Update packages | `sudo apt update` |
| Install Nginx | `sudo apt install nginx -y` |
| Check Nginx status | `sudo systemctl status nginx` |
| Check Apache | `sudo systemctl status apache2` |
| Check listening ports | `sudo ss -tulpn` |
| Test local HTTP | `curl -I http://localhost` |
| Test Nginx configuration | `sudo nginx -t` |
| Reload Nginx | `sudo systemctl reload nginx` |
| View Nginx configuration | `sudo nginx -T` |
| View error logs | `sudo tail -n 50 /var/log/nginx/error.log` |
| Check website files | `ls -la /var/www/html/` |
| Inspect permissions | `namei -l /var/www/html/` |

---

## Conclusion

The website was successfully deployed on AWS EC2 using Nginx and Cloudflare. The initial Cloudflare Error 521 and Nginx 403 Forbidden errors were resolved by configuring HTTPS, installing a Cloudflare Origin Certificate and correcting the Nginx index directive.

Public HTTPS access is now working, completing the website setup and secure connection between Cloudflare and the EC2 origin server.

