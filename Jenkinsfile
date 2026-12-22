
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
        bat '"C:\\Users\\jeevi\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t localhost:5000/student-demo-app:8 -t localhost:5000/student-demo-app:latest .'
    }
}

       stage('Push') {
    steps {
        bat '"C:\\Users\\jeevi\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" push localhost:5000/student-demo-app:8'

        bat '"C:\\Users\\jeevi\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" push localhost:5000/student-demo-app:latest'
    }
}
    }

    post {
        success {
            echo 'Docker images pushed successfully!'
        }
    }
}
