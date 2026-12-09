#!/bin/bash
set -e

# Update packages
apt-get update -y

# Install Nginx
apt-get install -y nginx

# Enable and start Nginx
systemctl enable nginx
systemctl start nginx

# Create AfyaLink landing page
cat <<'EOF' > /var/www/html/index.html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AfyaLink Cloud Server</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            text-align: center;
            padding: 80px 20px;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 12px;
            max-width: 650px;
            margin: auto;
        }
        h1 { color: #087e8b; }
        .status {
            color: green;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome to AfyaLink!</h1>
        <p>Your cloud virtual machine is successfully deployed.</p>
        <p class="status">Nginx Web Server: Running</p>
        <p>Operating System: Ubuntu Linux</p>
        <p>Cloud Platform: Amazon Web Services</p>
        <p>Deployment: Automated using EC2 User Data</p>
    </div>
</body>
</html>
EOF

# Set appropriate permissions
chmod 644 /var/www/html/index.html

# Restart Nginx
systemctl restart nginx

# Record deployment completion
echo "AfyaLink web server configuration completed." > /var/log/afyalink-setup.log
