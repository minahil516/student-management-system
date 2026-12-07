pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Set up Python') {
            steps {
                bat '"C:\\Users\\lenovo\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" --version'
                bat '"C:\\Users\\lenovo\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m venv jenkins-venv'
                bat 'jenkins-venv\\Scripts\\python.exe -m pip install --upgrade pip'
                bat 'jenkins-venv\\Scripts\\python.exe -m pip install -r requirements.txt'
                bat 'jenkins-venv\\Scripts\\python.exe -m pip install pytest'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'jenkins-venv\\Scripts\\python.exe -m pytest tests -v'
            }
        }
    }
}
