# AWS N-Tier Task Manager Application

## Project Overview

Designed and deployed a cloud-based Task Manager application using AWS N-Tier Architecture. The project separates the web, application, and database layers to improve security, maintainability, and scalability.

Users can create and view tasks through a web interface. The application processes requests through a Flask backend and stores task records in Amazon RDS MySQL.

## Architecture

**Request flow:**

Internet → Application Load Balancer → Web Server (Nginx) → Application Server (Flask/Gunicorn) → Amazon RDS (MySQL)

## AWS Services and Technologies

- **Amazon VPC:** Custom network environment.
- **Public and Private Subnets:** Network separation for different tiers.
- **Application Load Balancer:** Receives HTTP traffic and forwards requests to the web tier.
- **Amazon EC2:** Hosts the Nginx web server and Flask application server.
- **Amazon RDS (MySQL):** Stores task information.
- **Security Groups:** Controls traffic between the architecture layers.
- **Nginx:** Serves frontend files and reverse-proxies API requests.
- **Python Flask:** Provides REST API endpoints.
- **Gunicorn:** Runs the Flask application.
- **HTML, CSS and JavaScript:** Frontend interface.

## N-Tier Network Design

The application uses separate security groups to control communication:

| Security Group | Inbound traffic |
|---|---|
| ALB Security Group | HTTP 80 from the internet |
| Web Security Group | HTTP 80 from ALB Security Group |
| Application Security Group | TCP 5000 from Web Security Group |
| Database Security Group | TCP 3306 from Application Security Group |

The database is kept in private subnets and is not directly exposed to the internet.

## Application Features

- Create new tasks.
- Retrieve and display tasks.
- Update task information.
- Delete tasks.
- Store task records in MySQL.
- Access the application through the Load Balancer.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/tasks` | Retrieve tasks |
| POST | `/api/tasks` | Create a task |
| PUT | `/api/tasks/<id>` | Update a task |
| DELETE | `/api/tasks/<id>` | Delete a task |

## Deployment and Testing

1. Created a custom VPC with public and private subnets.
2. Configured route tables and network connectivity.
3. Created security groups for the ALB, web, application, and database tiers.
4. Launched EC2 instances for the web and application servers.
5. Configured Nginx to serve the frontend and forward `/api/` requests to the Flask application.
6. Deployed the Flask application using Gunicorn on port 5000.
7. Configured Amazon RDS MySQL for persistent data storage.
8. Connected the application to the RDS database.
9. Configured the Application Load Balancer to provide access to the application.
10. Tested task creation through the ALB and verified that the record was stored in RDS.

### Verification

Successfully tested task creation through the application endpoint.

Example response:

```json
{
  "id": 21,
  "is_done": false,
  "title": "My first AWS N-Tier task"
}
```

Verified the record directly in the MySQL `tasks` table.

## Key Learning Outcomes

- Understanding AWS N-Tier Architecture.
- Designing custom VPC networking.
- Configuring public and private subnets.
- Implementing security group communication between tiers.
- Configuring an Application Load Balancer.
- Deploying Flask applications on EC2.
- Configuring Nginx as a reverse proxy.
- Connecting Python applications to Amazon RDS.
- Troubleshooting HTTP errors and server connectivity.
- Testing REST APIs and database persistence.

## Future Improvements

- Configure HTTPS using AWS Certificate Manager.
- Implement Auto Scaling for the web and application tiers.
- Add monitoring and logging using Amazon CloudWatch.
- Automate infrastructure deployment using Terraform.
- Implement CI/CD automation.

## Repository

GitHub: https://github.com/aruncali/N-Tier-Architecture-aws

**Project:** AWS N-Tier Task Manager Application  
**Domain:** Cloud Computing | AWS | Python | Networking
