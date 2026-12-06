
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out project code'
            }
        }

        stage('Build') {
            steps {
                echo 'Building Personal Budget Management App'
            }
        }

        stage('Test') {
            steps {
                echo 'Running application checks'
                sh 'python --version'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker image'
                sh 'docker build -t personal-budget-app .'
            }
        }
    }
}
