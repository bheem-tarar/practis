# Deployment Steps for Heroku

1. Git initialize and commit changes:
   - cd photography
   - git init
   - git add .
   - git commit -m "Prepare for Heroku deployment"

2. Install Heroku CLI:
   - curl https://cli-assets.heroku.com/install.sh | sh

3. Login to Heroku:
   - heroku login

4. Create Heroku app:
   - heroku create your-app-name (replace with unique name)

5. Set environment variables on Heroku:
   - heroku config:set DJANGO_SECRET_KEY='your-secret-key' --app your-app-name
   - heroku config:set DJANGO_DEBUG=False --app your-app-name
   - heroku config:set DJANGO_ALLOWED_HOSTS='your-app-name.herokuapp.com'

6. Push to Heroku:
   - git push heroku main

7. Run migrations on Heroku:
   - heroku run python manage.py migrate --app your-app-name

8. Open the site:
   - heroku open --app your-app-name

9. For Google search:
   - Buy a domain from GoDaddy or similar.
   - Point domain to Heroku app.
   - Submit sitemap to Google Search Console.
