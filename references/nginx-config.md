# Nginx Deployment Config

## Server Block Template

```nginx
server {
    listen 80;
    server_name SUBDOMAIN.example.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    server_name SUBDOMAIN.example.com;

    ssl_certificate /etc/letsencrypt/live/SUBDOMAIN.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/SUBDOMAIN.example.com/privkey.pem;

    root /var/www/SITE_NAME/;
    index index.html;

    # No-cache HTML (prevent stale presentations)
    location ~* \.html$ {
        add_header Cache-Control "no-cache, no-store, must-revalidate";
        add_header Pragma "no-cache";
        add_header Expires "0";
    }

    # Cache assets aggressively
    location ~* \.(mp3|mp4|jpg|jpeg|png|gif|webp|svg|woff2|css|js)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # CORS for fonts/media if needed
    location ~* \.(woff2|mp3|mp4)$ {
        add_header Access-Control-Allow-Origin "*";
    }

    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

## SSL Setup (Certbot)

```bash
certbot --nginx -d SUBDOMAIN.example.com
```

## Deployment Script

```bash
#!/bin/bash
SITE=$1
SRC=$2
cp -r "$SRC"/* "/var/www/$SITE/"
chown -R www-data:www-data "/var/www/$SITE/"
nginx -t && systemctl reload nginx
echo "✅ Deployed to $SITE"
```
