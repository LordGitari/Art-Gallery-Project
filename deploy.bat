@echo off
echo Initializing Git repository...
git init

echo Adding all files...
git add .

echo Committing files...
git commit -m "Initial commit: Contemporary Arts Gallery website"

echo Adding remote repository...
echo REPLACE 'yourusername' with your actual GitHub username:
git remote add origin https://github.com/yourusername/gallery-website.git

echo Pushing to GitHub...
git branch -M main
git push -u origin main

echo Done! Your website should be live at:
echo https://yourusername.github.io/gallery-website/
pause