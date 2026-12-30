pipeline {
agent none
stages {
stage('Qualité et tests') {
agent { docker { image 'python:3.12-slim' } }
steps {
sh 'python -m venv .venv'
sh '.venv/bin/pip install -r requirements-dev.txt'
sh '.venv/bin/flake8 --exclude=.venv .'
sh '.venv/bin/python -m pytest -v --junitxml=results.xml'
}
post {
always { junit 'results.xml' }
}
}
stage('Image Docker') {
agent any
steps {
sh 'docker build -t calc-api:${BUILD_NUMBER} .'
}
}
stage('Préproduction') {
agent any
environment {
DB_PASSWORD = credentials('db-password')
}
steps {
sh 'DB_PASSWORD=$DB_PASSWORD TAG=$BUILD_NUMBER PORT=8001 docker compose -p preprod up -d --no-build --wait'
sh """docker compose -p preprod exec -T web python -c "import urllib.request as u; u.urlopen('http://localhost:8000/add/2/3')" """
}
}
stage('Validation') {
steps {
timeout(time: 1, unit: 'HOURS') {
input message: 'Déployer en production ?'
}
}
}
stage('Production') {
agent any
environment {
DB_PASSWORD = credentials('db-password')
}
steps {
sh 'DB_PASSWORD=$DB_PASSWORD TAG=$BUILD_NUMBER docker compose -p calc up -d --no-build --wait'
sh 'docker compose -p calc ps'
}
}
}
post {
success { echo 'Pipeline réussi' }
failure { echo 'Pipeline en échec' }
}
}
