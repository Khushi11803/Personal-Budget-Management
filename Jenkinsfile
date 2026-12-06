
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Project fetched from GitHub successfully'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Personal Budget Management App'
                sh 'test -f app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Checking project files'
                sh 'test -f requirements.txt'
                sh 'test -f templates/index.html'
                echo 'All project file checks passed!'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Checking Docker configuration'
                sh 'test -f Dockerfile'
                echo 'Dockerfile found. Docker image was built separately using Docker Desktop.'
            }
        }
    }
}
