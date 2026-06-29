pipeline {
    agent any

    environment {
        DOCKER_USER = "shree270398"
        JAVA_IMAGE = "shree270398/java-backend:v1"
        PYTHON_IMAGE = "shree270398/python-frontend:v1"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Java') {
            steps {
                sh 'mvn clean package -DskipTests'
            }
        }

        stage('Build Docker Images') {
            steps {
                sh 'docker build -t $JAVA_IMAGE .'
                sh 'docker build -t $PYTHON_IMAGE ./python-frontend'
            }
        }

        stage('Push Images to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USERNAME',
                    passwordVariable: 'DOCKER_PASSWORD'
                )]) {

                    sh '''
                    echo $DOCKER_PASSWORD | docker login -u $DOCKER_USERNAME --password-stdin

                    docker push $JAVA_IMAGE
                    docker push $PYTHON_IMAGE

                    docker logout
                    '''
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                kubectl apply -f k8s/java-deployment.yaml
                kubectl apply -f k8s/java-service.yaml

                kubectl apply -f k8s/python-deployment.yaml
                kubectl apply -f k8s/python-service.yaml
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh 'kubectl get pods'
                sh 'kubectl get services'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline Completed Successfully!'
        }

        failure {
            echo 'Pipeline Failed!'
        }
    }
}

