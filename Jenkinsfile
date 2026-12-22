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
                sh 'python -m py_compile app.py'
                sh 'docker build -t $IMAGE:latest .'
            }
        }

        stage('Push Image') {
            steps {
                sh 'docker tag $IMAGE:latest localhost:5000/$IMAGE:latest'
                sh 'docker push localhost:5000/$IMAGE:latest'
            }
        }
    }
}
