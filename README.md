# 3-Tier Architecture Demo (Task Manager)

| Tier | Tech | Folder |
|------|------|--------|
| Presentation | HTML, CSS, JS (Nginx / any static host) | `presentation/` |
| Application | Python Flask REST API | `application/` |
| Database | MySQL (local or Amazon RDS) | `database/` |

## Run locally
1. Database: `mysql -u root -p < database/schema.sql`
2. Application:
   ```
   cd application
   pip install -r requirements.txt
   cp .env.example .env     # edit DB credentials
   python app.py
   ```
3. Presentation: `cd presentation && python -m http.server 8000` → open http://localhost:8000

## Deploy on AWS
- DB tier: create an RDS MySQL instance, run `schema.sql`, allow port 3306 only from the app server's security group.
- App tier: EC2 instance, set `.env` to the RDS endpoint, run `gunicorn -b 0.0.0.0:5000 app:app`, open port 5000.
- Presentation tier: separate EC2 with Nginx (or S3 static hosting) serving `presentation/`; set `API` in `script.js` to the app tier's address.
