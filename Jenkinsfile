pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                echo 'Cloning project...'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing dependencies...'
                bat 'pip install -r requirements.txt --ignore-installed pywin32'
            }
        }

        stage('Train ML Model') {
            steps {
                echo 'Training model with MLFlow tracking...'
                bat 'python train_model.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                bat 'docker build -t loan-api .'
            }
        }

        stage('Deploy Container') {
            steps {
                echo 'Deploying container...'
                bat 'docker run -d -p 8000:8000 --name loan-container loan-api || echo Container already running'
            }
        }

    }

    post {
        success {
            echo 'Pipeline SUCCESS - API running at http://localhost:8000'
        }
        failure {
            echo 'Pipeline FAILED - check logs above'
        }
    }
}