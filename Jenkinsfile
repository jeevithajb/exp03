pipeline {
    agent any

    environment {
        IMAGE = "student-demo-app"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                bat 'python -m py_compile app.py'
                bat 'docker build -t $IMAGE:latest .'
            }
        }

        stage('Push Image') {
            steps {
                bat 'docker tag $IMAGE:latest localhost:5000/$IMAGE:latest'
                bat 'docker push localhost:5000/$IMAGE:latest'
            }
        }
    }
}
