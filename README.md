# Multi-Container Docker Application with Nginx Reverse Proxy

## Overview

This project demonstrates a multi-container architecture using Docker Compose. It consists of:

* Frontend Container (Nginx Static Website)
* Backend Container (FastAPI)
* MySQL Database
* Redis Cache
* Nginx Reverse Proxy

The application is deployed on an AWS EC2 instance and accessible through a public IP address.

## Architecture

```text
Internet
   |
   v
Nginx Reverse Proxy
   |
+--+--+
|     |
v     v
Frontend   FastAPI Backend
              |
        +-----+-----+
        |           |
        v           v
      MySQL       Redis
```

## Technologies Used

* Docker
* Docker Compose
* Nginx
* Python FastAPI
* MySQL 8
* Redis
* AWS EC2
* Linux

## Project Structure

```text
project/
├── docker-compose.yaml
├── nginx/
│   └── nginx.conf
├── front/
│   ├── Dockerfile
│   └── index.html
├── back/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
```

## Features

* Reverse proxy using Nginx
* Frontend served through Nginx container
* FastAPI backend API
* MySQL database container
* Redis cache container
* Container networking using Docker Compose
* Accessible from browser through EC2 Public IP

## Setup

### Clone Repository

```bash
git clone <repository-url>
cd project
```

### Start Application

```bash
docker compose up -d --build
```

### Check Containers

```bash
docker ps
```

## Testing

### Frontend

```bash
curl http://localhost
```

### Backend API

```bash
curl http://localhost/api
```

Response:

```json
{
  "message": "Backend Working"
}
```

## Deployment

This project was deployed on AWS EC2 using Docker and Docker Compose.
