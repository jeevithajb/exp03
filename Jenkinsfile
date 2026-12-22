
pipeline {
    agent any

    environment {
        REGISTRY = "localhost:5000"
        IMAGE = "student-demo-app"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

stage('Test') {
    steps {
        bat '"C:\\Users\\jeevi\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe" -m py_compile app.py'
    }
}

        stage('Build') {
            steps {
                bat "docker build -t ${REGISTRY}/${IMAGE}:${BUILD_NUMBER} -t ${REGISTRY}/${IMAGE}:latest ."
            }
        }

        stage('Push') {
            steps {
                bat "docker push ${REGISTRY}/${IMAGE}:${BUILD_NUMBER}"
                bat "docker push ${REGISTRY}/${IMAGE}:latest"
            }
        }
    }

    post {
        success {
            echo 'Docker images pushed successfully!'
        }
    }
}
